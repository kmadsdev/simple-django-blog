# posts (databases/posts.sqlite)

| field      | type                    | constraints                                     |
|------------|-------------------------|-------------------------------------------------|
| id         | `INTEGER` `PRIMARY KEY` | `NOT NULL`                                      |
| author     | `INTEGER` `FOREIGN KEY` | `NOT NULL` AND `REFERENCES users(id)`           |
| title      | `TEXT`                  | `NOT NULL` AND `LENGTH() BETWEEN 5 AND 55`      |
| content    | `TEXT`                  | `NOT NULL` AND `LENGTH() BETWEEN 5 AND 255`     |
| excerpt    | `TEXT`                  | `LENGTH() BETWEEN 5 AND 85`                     |
| tags       | `TEXT` `DEFAULT '[]'`   | `json_valid()` AND `json_type() = 'array'`      |
| created_at | `DATE`                  | `NOT NULL` AND `IS DATE()` AND `>= DATE('NOW')` |
| updated_at | `DATE`                  | `NOT NULL` AND `IS DATE()` AND `>= DATE('NOW')` |

# users (databases/users.sqlite)

| field       | type                    | constraints                                |
|-------------|-------------------------|--------------------------------------------|
| id          | `INTEGER` `PRIMARY KEY` | `NOT NULL`                                 |
| name        | `TEXT`                  | `LENGTH() BETWEEN 1 AND 12` AND `NOT NULL` |
| email       | `TEXT`                  | `LENGTH() BETWEEN 1 AND 12` AND `NOT NULL` |
| password    | `TEXT`                  | `LENGTH() BETWEEN 6 AND 99` AND `NOT NULL` |
| username    | `TEXT`                  | `LENGTH() BETWEEN 1 AND 12` AND `NOT NULL` |
| headline    | `TEXT`                  | `LENGTH() BETWEEN 5 AND 35`      |
| description | `TEXT`                  | `LENGTH() BETWEEN 5 AND 255`     |
| role        | `TEXT`                  | `LENGTH() BETWEEN 5 AND 55`      |
| created_at  | `DATE`                  | `IS DATE()` AND `>= DATE('NOW')` |

# admins (databases/admins.sqlite)

| field        | type                    | constraints                                     |
|--------------|-------------------------|-------------------------------------------------|
| id           | `INTEGER` `PRIMARY KEY` | `NOT NULL`                                      |
| user_id      | `INTEGER` `FOREIGN KEY` | `NOT NULL` AND `REFERENCES users(id)`           |
| username     | `TEXT`                  | `LENGTH() BETWEEN 1 AND 12`                     |
| auth_token   | `TEXT`                  | `NOT NULL` AND `LENGTH() BETWEEN 12 AND 125`    |
| email        | `TEXT`                  | `LENGTH() BETWEEN 5 AND 55`                     |
| password     | `TEXT`                  | `LENGTH() BETWEEN 12 AND 99`                    |
| login_expiry | `DATE`                  | `IS DATE()`                                     |
| created_at   | `DATE`                  | `IS DATE()` AND `>= DATE('NOW')`                |
| updated_at   | `DATE`                  | `NOT NULL` AND `IS DATE()` AND `>= DATE('NOW')` |
