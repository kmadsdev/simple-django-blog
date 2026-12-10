# Athentication

## Guest

A guest can sign on the `https://example.com/auth/register` page by answering:
- Name (up to 12 chars) *
- E-mail (name@example.com) *
- Password (at least 6 chars) *
- Username (up to 12 chars) *

Optionally (after logged in):
- Role (up to 55 chars)
- Headline (Up to 35 chars)
- Description (up to 255 chars)

## Member

A member can log on the `https://example.com/auth/login` page using:
- E-mail (name@example.com)
- Password (at least 6 chars)

Or a stored token on localstorage.

## Admin

An admin can log on the `https://example.com/admin/auth/login` page using E-mail (name@example.com) + Password (at least 12 chars) or Acess Token (at least 12 chars).
Or an stored token on localstorage, which refreshed everyday at 0:00 UTC-0.

### Admin Credentials

Available at [.env](./../.env).
