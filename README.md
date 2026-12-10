# Simple Django Blog

Simple full-stack monolith application made with Django (Python) and React Vite (JS).

# How it works

There is two tiers of users: guest and member.

A Guest can:
- See up to the 25 latest posts
- See all profiles and posts made by these profiles
- Search specific posts (by name)
- Acess a specific post with the URL

A Member can:
- See all posts by all other users
- See all profiles and posts made by these profiles
- Search specific posts (by name)
- Acess a specific post with the URL
- See all his posts
- Publish a post
- Delete his own post
- Edit his posts

# Folder Architecture

- Documentation: [~/docs/](./docs/)
- Frontend Source: [~/frontend/](./frontend/)
- Gateway Source: [~/gateway/](./gateway/)
- Backend Source: [~/backend/](./backend/)
- Databases: [~/dabases/](./dabases/)

# Backend

Url: http://localhost:8000/

## API Endpoints

| Method | Endpoint            | Auth Required | Description                     |
|--------|---------------------|---------------|---------------------------------|
| POST   | `/auth/login`       | No            | User login                      |
| GET    | `/user/profile`     | Yes           | Get current user profile        |
| GET    | `/posts/all`        | No            | List all posts (paginated)      |
| GET    | `/posts/by-me`      | Yes           | List authenticated user's posts |
| GET    | `/posts/by-user`    | No            | List posts by a specific user   |
| POST   | `/posts/publish`    | Yes           | Create a new post               |
| POST   | `/posts/edit`       | Yes           | Edit an existing post           |
| DELETE | `/posts/by-id`      | Yes           | Delete a post                   |
| GET    | `/admin/dashboard`  | Yes (staff)   | Admin dashboard stats           |
| POST   | `/admin/auth/login` | No            | Admin login                     |
| GET    | `/health`           | No            | Health check                    |

# Example Request `GET /posts/all`

**Request**:
```bash
curl -X GET "http://localhost:8000/posts/all?page=1&page_size=1" \
-H "Authorization: Bearer <acess_token>"
```

**Response (200 OK)**:
```json
{
    "count": 47,
    "page": 1,
    "page_size": 1,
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

# Frontend

Url: http://localhost:3000/

## Pages

| Route                       | Description                          |
|-----------------------------|--------------------------------------|
| `/`                         | Landing page                         |
| `/auth/login`               | Member login                         |
| `/auth/register`            | Guest to member registration         |
| `/home`                     | Home feed (guest accessible)         |
| `/posts/latest`             | Latest n posts                       |
| `/posts/new`                | Create new post (member only)        |
| `/users/<username>/profile` | User profile page (member only)      |
| `/users/<username>/posts`   | User's posts list (guest accessible) |
| `/settings/profile`         | Edit user settings (member only)     |
| `/admin`                    | Admin entry point                    |
| `/admin/auth/login`         | Admin login                          |
| `/admin/auth`               | Admin auth redirect/logout           |
| `/admin/dashboard`          | Admin dashboard                      |
