Little Lemon Capstone Project - API paths for peer review
============================================================

Base URL (local development): http://127.0.0.1:8000

Homepage (static HTML served by Django):
/

Admin site:
/admin/

Authentication / Registration (Djoser):
/auth/users/                -> POST to register a new user
/auth/users/me/             -> GET current logged-in user's details
/auth/jwt/create/           -> POST username & password to obtain access/refresh tokens
/auth/jwt/refresh/          -> POST refresh token to obtain a new access token
/auth/token/login/          -> POST to obtain a legacy auth token (Djoser token auth)

Menu API:
/api/menu-items/            -> GET (list, public) / POST (create, auth required)
/api/menu-items/<id>/       -> GET / PUT / PATCH / DELETE a single menu item
/api/categories/            -> GET (list) / POST (create, auth required)

Table Booking API:
/api/bookings/              -> GET (list your bookings) / POST (create, auth required)
/api/bookings/<id>/         -> GET / PUT / PATCH / DELETE a single booking (auth required)

Notes for reviewers:
- To test authenticated endpoints in Insomnia, first register a user at
  /auth/users/, then get a token from /auth/jwt/create/, and set it as a
  Bearer token in the Auth tab for subsequent requests.
- Run unit tests with: python manage.py test
