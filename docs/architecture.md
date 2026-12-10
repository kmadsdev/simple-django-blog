# Architecture

Stack:
- Frontend: React + Vite (JavaScript)
- Backend: Django (Python)
- Database: SQLite
- Design: Monolith
- Host: Local

Flow:
```
User -> Frontend (static) -> Middleware (api.js) -> Backend (serverless)
        +-> localstorage                            +-> SQLite
```

`frontend/` -> `gateway/` -> `backend/` -> `databases/( posts.sqlite, users.sqlite, admins.sqlite )`
