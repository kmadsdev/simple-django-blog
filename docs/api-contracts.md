# API Payloads

## Authentication

### Example Request `POST /auth/login`

**Request**:
```bash
curl -X POST "http://localhost:8000/auth/login" \
-H "Content-Type: application/json" \
-d '{
    "email": "user@example.com",
    "password": "securepassword123"
}'
```

**Response (200 OK)**:
```json
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh_token": "dGhpcyBpcyBhIHJlZnJlc2ggdG9rZW4...",
    "user": {
        "id": 1,
        "email": "user@example.com",
        "username": "johndoe"
    }
}
```

---

## User Profile

### Example Request `GET /user/profile`

**Request**:
```bash
curl -X GET "http://localhost:8000/user/profile" \
-H "Authorization: Bearer <access_token>"
```

**Response (200 OK)**:
```json
{
    "id": 1,
    "email": "user@example.com",
    "username": "johndoe",
    "created_at": "2026-01-15T10:30:00Z"
}
```

---

## Posts

### Example Request `GET /posts/all`

**Request**:
```bash
curl -X GET "http://localhost:8000/posts/all?page=1&page_size=10" \
-H "Authorization: Bearer <access_token>"
```

**Response (200 OK)**:
```json
{
    "count": 47,
    "page": 1,
    "page_size": 10,
    "results": [
        {
            "id": 1,
            "title": "Getting Started with Django",
            "excerpt": "Django fundamentals",
            "content": "Django is a high-level Python web framework...",
            "author": {
                "id": 2,
                "username": "johndoe"
            },
            "tags": ["Web", "Backend", "Python", "Django", "Beginners"],
            "created_at": "2026-12-01T14:20:00Z",
            "updated_at": "2026-12-01T14:20:00Z"
        },
        {
            "id": 2,
            "title": "React Best Practices",
            "excerpt": "Modern React patterns",
            "content": "When building React applications...",
            "author": {
                "id": 3,
                "username": "devmike"
            },
            "tags": ["Web", "Frontend", "JavaScript", "React"],
            "created_at": "2026-12-05T09:45:00Z",
            "updated_at": "2026-12-06T11:00:00Z"
        }
    ] 
}
```

---

### Example Request `GET /posts/by-me`

**Request**:
```bash
curl -X GET "http://localhost:8000/posts/by-me?page=1&page_size=10" \
-H "Authorization: Bearer <access_token>"
```

**Response (200 OK)**:
```json
{
    "count": 3,
    "page": 1,
    "page_size": 10,
    "results": [
        {
            "id": 5,
            "title": "My First Post",
            "excerpt": "Introduction to my blog",
            "content": "This is the content of my first blog post...",
            "author": {
                "id": 1,
                "username": "johndoe"
            },
            "tags": ["Personal", "Intro"],
            "created_at": "2026-12-08T16:30:00Z",
            "updated_at": "2026-12-08T16:30:00Z"
        }
    ] 
}
```

---

### Example Request `GET /posts/by-user`

**Request**:
```bash
curl -X GET "http://localhost:8000/posts/by-user?user_id=2&page=1&page_size=10" \
-H "Authorization: Bearer <access_token>"
```

**Response (200 OK)**:
```json
{
    "count": 5,
    "page": 1,
    "page_size": 10,
    "results": [
        {
            "id": 1,
            "title": "Getting Started with Django",
            "excerpt": "Django fundamentals",
            "content": "Django is a high-level Python web framework...",
            "author": {
                "id": 2,
                "username": "johndoe"
            },
            "tags": ["Web", "Backend", "Python", "Django", "Beginners"],
            "created_at": "2026-12-01T14:20:00Z",
            "updated_at": "2026-12-01T14:20:00Z"
        }
    ] 
}
```

---

### Example Request `POST /posts/publish`

**Request**:
```bash
curl -X POST "http://localhost:8000/posts/publish" \
-H "Authorization: Bearer <access_token>" \
-H "Content-Type: application/json" \
-d '{
    "title": "Understanding Django ORM",
    "content": "The Django ORM provides a powerful way to interact with your database...",
    "tags": ["Python", "Django", "Backend"]
}'
```

**Response (201 Created)**:
```json
{
    "id": 6,
    "title": "Understanding Django ORM",
    "excerpt": "Deep dive into Django ORM",
    "content": "The Django ORM provides a powerful way to interact with your database...",
    "author": {
        "id": 1,
        "username": "johndoe"
    },
    "tags": ["Python", "Django", "Backend"],
    "created_at": "2026-12-09T12:00:00Z",
    "updated_at": "2026-12-09T12:00:00Z"
}
```

---

### Example Request `POST /posts/edit`

**Request**:
```bash
curl -X POST "http://localhost:8000/posts/edit" \
-H "Authorization: Bearer <access_token>" \
-H "Content-Type: application/json" \
-d '{
    "post_id": 6,
    "title": "Understanding Django ORM (Updated)",
    "content": "The Django ORM provides a powerful way to interact with your database. This is the updated content...",
    "tags": ["Python", "Django", "Backend", "Advanced"]
}'
```

**Response (200 OK)**:
```json
{
    "id": 6,
    "title": "Understanding Django ORM (Updated)",
    "excerpt": "Deep dive into Django ORM",
    "content": "The Django ORM provides a powerful way to interact with your database. This is the updated content...",
    "author": {
        "id": 1,
        "username": "johndoe"
    },
    "tags": ["Python", "Django", "Backend", "Advanced"],
    "created_at": "2026-12-09T12:00:00Z",
    "updated_at": "2026-12-09T14:30:00Z"
}
```

---

### Example Request `DELETE /posts/by-id`

**Request**:
```bash
curl -X DELETE "http://localhost:8000/posts/by-id?post_id=6" \
-H "Authorization: Bearer <access_token>"
```

**Response (204 No Content)**:
```json
{}
```

---

## Admin

### Example Request `GET /admin/dashboard`

**Request**:
```bash
curl -X GET "http://localhost:8000/admin/dashboard" \
-H "Authorization: Bearer <access_token>"
```

**Response (200 OK)**:
```json
{
    "total_users": 150,
    "total_posts": 47,
    "posts_today": 3,
    "new_users_this_week": 12
}
```

---

### Example Request `POST /admin/auth/login`

**Request**:
```bash
curl -X POST "http://localhost:8000/admin/auth/login" \
-H "Content-Type: application/json" \
-d '{
    "email": "admin@example.com",
    "password": "adminpassword123"
}'
```

**Response (200 OK)**:
```json
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh_token": "dGhpcyBpcyBhIHJlZnJlc2ggdG9rZW4...",
    "user": {
        "id": 1,
        "email": "admin@example.com",
        "username": "admin",
        "is_staff": true
    }
}
```

---

## Health Check

### Example Request `GET /health`

**Request**:
```bash
curl -X GET "http://localhost:8000/health"
```

**Response (200 OK)**:
```json
{
    "status": "ok",
    "version": "1.0.0"
}
```

---

## Error Responses

All endpoints may return errors in this format:

**Response (4xx/5xx)**:
```json
{
    "error": {
        "code": "VALIDATION_ERROR",
        "message": "Title is required.",
        "details": {}
    }
}
```

### Error codes
| Code               | HTTP | Description |
|--------------------|------|-------------|
| `AUTH_REQUIRED`    | 401  | No valid authentication token provided |
| `VALIDATION_ERROR` | 400  | Request body failed validation |
| `NOT_FOUND`        | 404  | Resource not found |
| `FORBIDDEN`        | 403  | User lacks permission for this action |
| `SERVER_ERROR`     | 500  | Unexpected server error |
