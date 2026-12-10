# Frontend Routes

| Route                       | Description                        | Auth Required |
|-----------------------------|------------------------------------|---------------|
| `/`                         | Landing page                       | No            |
| `/auth/login`               | User login                         | No            |
| `/auth/register`            | User registration                  | No            |
| `/home`                     | Home feed (guest accessible)       | No            |
| `/posts/latest`             | Latest 25 posts (guest accessible) | No            |
| `/posts/new`                | Create new post                    | Yes           |
| `/users/<username>/profile` | User profile page                  | No            |
| `/users/<username>/posts`   | User's posts list                  | No            |
| `/settings/profile`         | Edit user settings                 | Yes           |
| `/admin`                    | Admin entry point                  | Yes (staff)   |
| `/admin/auth/login`         | Admin login                        | No            |
| `/admin/auth`               | Admin auth redirect/logout         | Yes (staff)   |
| `/admin/dashboard`          | Admin dashboard                    | Yes (staff)   |
