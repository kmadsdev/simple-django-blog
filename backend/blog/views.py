import hashlib
import json
import os
from datetime import date, timedelta
import requests
from django.conf import settings as django_settings
from django.db.models import Q, Count
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import User, Post, Admin


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _error(message, code="VALIDATION_ERROR", details=None):
    return Response(
        {"error": {"code": code, "message": message, "details": details or {}}},
        status=status.HTTP_400_BAD_REQUEST,
    )


def _require_auth(request):
    """Return (user, error_response) — user is None when auth failed."""
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    if not token:
        return None, Response(
            {"error": {"code": "AUTH_REQUIRED", "message": "No valid authentication token provided"}},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    # Check regular user (token stored as auth_token in Admin table for simplicity)
    try:
        user = User.objects.get(username=token)  # simplified: username == token
        return user, None
    except User.DoesNotExist:
        pass

    # Check admin
    try:
        admin = Admin.objects.select_related("user").get(auth_token=token)
        if admin.login_expiry and date.today() > admin.login_expiry:
            return None, Response(
                {"error": {"code": "AUTH_REQUIRED", "message": "Token expired"}},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        return admin.user, None
    except Admin.DoesNotExist:
        pass

    return None, Response(
        {"error": {"code": "AUTH_REQUIRED", "message": "Invalid token"}},
        status=status.HTTP_401_UNAUTHORIZED,
    )


def _paginate(queryset, request):
    """Return a paginated dict matching the agreed contract."""
    page = int(request.query_params.get("page", 1))
    page_size = int(request.query_params.get("page_size", 10))

    start = (page - 1) * page_size
    end = start + page_size
    results = list(queryset[start:end])

    from .serializers import PostSerializer
    return Response({
        "count": queryset.count(),
        "page": page,
        "page_size": page_size,
        "results": PostSerializer(results, many=True).data,
    })


def _check_gateway_health():
    """Check if the gateway is reachable on :3388/health."""
    try:
        url = os.environ.get("GATEWAY_URL", "http://localhost:3388")
        path = os.environ.get("GATEWAY_HEALTH_PATH", "/health")
        timeout = int(os.environ.get("GATEWAY_TIMEOUT_SECONDS", 3))
        resp = requests.get(f"{url}{path}", timeout=timeout)
        return resp.status_code in (200, 201)
    except Exception:
        return False


# ---------------------------------------------------------------------------
# Health Check  — GET /health
# ---------------------------------------------------------------------------

@api_view(["GET"])
def health_check(request):
    """Returns {"status": "ok", ...} (no auth)."""

    version = "1.0.0"
    is_database_healthy = True

    try:
        User.objects.count()
    except Exception:
        is_database_healthy = False

    is_gateway_healthy = _check_gateway_health()

    return Response({
        "status": "ok",
        "gateway": ("up" if is_gateway_healthy else "down"),
        "database": ("up" if is_database_healthy else "down"),
        "version": version,
    }, status=status.HTTP_200_OK)


# ---------------------------------------------------------------------------
# Auth  — POST /auth/login
# ---------------------------------------------------------------------------

@api_view(["POST"])
def login(request):
    """Validates email+password with hash comparison, returns tokens + user data."""
    email = request.data.get("email", "")
    password = request.data.get("password", "")

    if not email or not password:
        return _error("Email and password are required.")

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return _error("Invalid credentials.", "AUTH_REQUIRED")

    if not user.check_password(password):
        return _error("Invalid credentials.", "AUTH_REQUIRED")

    token = f"token-{user.id}-{user.username}"

    return Response({
        "access_token": token,
        "refresh_token": f"refresh-{user.id}",
        "user": {
            "id": user.id,
            "email": user.email,
            "username": user.username,
        },
    }, status=status.HTTP_200_OK)


# ---------------------------------------------------------------------------
# User Profile  — GET /user/profile
# ---------------------------------------------------------------------------

@api_view(["GET"])
def profile(request):
    """Returns current authenticated user's profile (requires token)."""
    user, err = _require_auth(request)
    if err:
        return err

    from .serializers import UserSerializer
    return Response(UserSerializer(user).data, status=status.HTTP_200_OK)


# ---------------------------------------------------------------------------
# Posts  — GET /posts/all
# ---------------------------------------------------------------------------

@api_view(["GET"])
def all_posts(request):
    """Paginated list of all posts (page, page_size params)."""
    queryset = Post.objects.select_related("author").order_by("-created_at")
    return _paginate(queryset, request)


# ---------------------------------------------------------------------------
# Posts  — GET /posts/by-me
# ---------------------------------------------------------------------------

@api_view(["GET"])
def my_posts(request):
    """Paginated list of logged-in user's own posts."""
    user, err = _require_auth(request)
    if err:
        return err

    queryset = Post.objects.select_related("author").filter(author=user).order_by("-created_at")
    return _paginate(queryset, request)


# ---------------------------------------------------------------------------
# Posts  — GET /posts/by-user
# ---------------------------------------------------------------------------

@api_view(["GET"])
def user_posts(request):
    """Paginated list for a specific ?user_id= (no auth required)."""
    user_id = request.query_params.get("user_id")
    if not user_id:
        return _error("user_id query parameter is required.")

    try:
        target_user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response(
            {"error": {"code": "NOT_FOUND", "message": "User not found"}},
            status=status.HTTP_404_NOT_FOUND,
        )

    queryset = Post.objects.select_related("author").filter(author=target_user).order_by("-created_at")
    return _paginate(queryset, request)


# ---------------------------------------------------------------------------
# Posts  — POST /posts/publish
# ---------------------------------------------------------------------------

@api_view(["POST"])
def publish_post(request):
    """Creates a new post, requires token + body (title, content, optional tags)."""
    user, err = _require_auth(request)
    if err:
        return err

    title = request.data.get("title", "")
    content = request.data.get("content", "")
    tags_raw = request.data.get("tags", [])

    if not title or len(title.strip()) < 5:
        return _error("Title is required and must be at least 5 characters.")
    if not content or len(content.strip()) < 5:
        return _error("Content is required and must be at least 5 characters.")

    # Validate tags
    try:
        tags = json.loads(tags_raw) if isinstance(tags_raw, str) else list(tags_raw)
        assert isinstance(tags, list)
    except (json.JSONDecodeError, AssertionError):
        return _error("Tags must be a JSON array.", "VALIDATION_ERROR", {"tags": tags_raw})

    post = Post.objects.create(
        author=user,
        title=title.strip(),
        content=content.strip(),
        excerpt=content.strip()[:85] if len(content) > 85 else content.strip(),
        tags=tags,
    )

    from .serializers import PostSerializer
    return Response(PostSerializer(post).data, status=status.HTTP_201_CREATED)


# ---------------------------------------------------------------------------
# Posts  — POST /posts/edit
# ---------------------------------------------------------------------------

@api_view(["POST"])
def edit_post(request):
    """Updates an existing post by post_id, requires token + ownership check."""
    user, err = _require_auth(request)
    if err:
        return err

    post_id = request.data.get("post_id")
    title = request.data.get("title")
    content = request.data.get("content")
    tags_raw = request.data.get("tags")

    if not post_id:
        return _error("post_id is required.")

    try:
        post = Post.objects.select_related("author").get(id=post_id)
    except Post.DoesNotExist:
        return Response(
            {"error": {"code": "NOT_FOUND", "message": "Post not found"}},
            status=status.HTTP_404_NOT_FOUND,
        )

    if post.author != user:
        return Response(
            {"error": {"code": "FORBIDDEN", "message": "You can only edit your own posts"}},
            status=status.HTTP_403_FORBIDDEN,
        )

    if title is not None:
        if len(title.strip()) < 5 or len(title.strip()) > 55:
            return _error("Title must be between 5 and 55 characters.")
        post.title = title.strip()

    if content is not None:
        if len(content.strip()) < 5 or len(content.strip()) > 255:
            return _error("Content must be between 5 and 255 characters.")
        post.content = content.strip()
        post.excerpt = content.strip()[:85] if len(content) > 85 else content.strip()

    if tags_raw is not None:
        try:
            tags = json.loads(tags_raw) if isinstance(tags_raw, str) else list(tags_raw)
            assert isinstance(tags, list)
        except (json.JSONDecodeError, AssertionError):
            return _error("Tags must be a JSON array.", "VALIDATION_ERROR", {"tags": tags_raw})
        post.tags = tags

    post.save()

    from .serializers import PostSerializer
    return Response(PostSerializer(post).data, status=status.HTTP_200_OK)


# ---------------------------------------------------------------------------
# Posts  — DELETE /posts/by-id
# ---------------------------------------------------------------------------

@api_view(["DELETE"])
def delete_post(request):
    """Deletes a post by ?post_id=, requires token + ownership check."""
    user, err = _require_auth(request)
    if err:
        return err

    post_id = request.query_params.get("post_id")
    if not post_id:
        return _error("post_id query parameter is required.")

    try:
        post = Post.objects.select_related("author").get(id=post_id)
    except Post.DoesNotExist:
        return Response(
            {"error": {"code": "NOT_FOUND", "message": "Post not found"}},
            status=status.HTTP_404_NOT_FOUND,
        )

    if post.author != user:
        return Response(
            {"error": {"code": "FORBIDDEN", "message": "You can only delete your own posts"}},
            status=status.HTTP_403_FORBIDDEN,
        )

    post.delete()
    return Response({}, status=status.HTTP_204_NO_CONTENT)


# ---------------------------------------------------------------------------
# Admin  — GET /admin/dashboard
# ---------------------------------------------------------------------------

@api_view(["GET"])
def admin_dashboard(request):
    """Returns stats (total_users, total_posts, etc.), requires staff auth."""
    user, err = _require_auth(request)
    if err:
        return err

    # Check if the authenticated user is an admin
    try:
        Admin.objects.get(user=user)
    except Admin.DoesNotExist:
        return Response(
            {"error": {"code": "FORBIDDEN", "message": "Admin access required"}},
            status=status.HTTP_403_FORBIDDEN,
        )

    total_users = User.objects.count()
    total_posts = Post.objects.count()
    posts_today = Post.objects.filter(created_at=date.today()).count()
    new_users_this_week = User.objects.filter(
        created_at__gte=date.today() - timedelta(days=7)
    ).count()

    return Response({
        "total_users": total_users,
        "total_posts": total_posts,
        "posts_today": posts_today,
        "new_users_this_week": new_users_this_week,
    }, status=status.HTTP_200_OK)


# ---------------------------------------------------------------------------
# Admin Auth  — POST /admin/auth/login
# ---------------------------------------------------------------------------

@api_view(["POST"])
def admin_login(request):
    """Validates admin credentials with hash comparison, returns tokens."""
    email = request.data.get("email", "")
    password = request.data.get("password", "")

    if not email or not password:
        return _error("Email and password are required.")

    try:
        admin = Admin.objects.select_related("user").get(email=email)
    except Admin.DoesNotExist:
        return _error("Invalid credentials.", "AUTH_REQUIRED")

    if not admin.check_password(password):
        return _error("Invalid credentials.", "AUTH_REQUIRED")

    token = f"admin-token-{admin.user.id}-{admin.user.username}"

    return Response({
        "access_token": token,
        "refresh_token": f"admin-refresh-{admin.user.id}",
        "user": {
            "id": admin.user.id,
            "email": admin.user.email,
            "username": admin.user.username,
            "is_staff": True,
        },
    }, status=status.HTTP_200_OK)
