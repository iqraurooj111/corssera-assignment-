# Little Lemon Capstone Project

A Django + Django REST Framework backend for the Little Lemon restaurant:
a static homepage, a menu API, a table-booking API, MySQL persistence,
user registration/authentication (Djoser + JWT), and unit tests.

## 1. Requirements

- Python 3.9+
- MySQL server running locally (or accessible remotely)
- pip / a virtual environment tool

## 2. Setup

```bash
# 1. Clone the repo
git clone <your-github-repo-url>
cd littlelemon

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

## 3. Configure the MySQL database

Create a database in MySQL:

```sql
CREATE DATABASE littlelemon CHARACTER SET utf8mb4;
```

Set the following environment variables to match your MySQL setup (or edit
the defaults directly in `littlelemon/settings.py`):

```bash
export DB_NAME=littlelemon
export DB_USER=root
export DB_PASSWORD=yourpassword
export DB_HOST=localhost
export DB_PORT=3306
```

On Windows (PowerShell): `$env:DB_NAME="littlelemon"` etc.

## 4. Migrate and create an admin user

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

## 5. Run the server

```bash
python manage.py runserver
```

- Homepage: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- API root: http://127.0.0.1:8000/api/

## 6. API overview

See `Readme.txt` for the full list of paths. Quick start:

1. Register a user: `POST /auth/users/` with `username`, `password`, `re_password`
2. Get a token: `POST /auth/jwt/create/` with `username`, `password`
3. Use the returned `access` token as a **Bearer token** in the `Authorization`
   header (or the Auth tab in Insomnia) for authenticated requests such as
   `POST /api/bookings/` or `POST /api/menu-items/`.

## 7. Testing with Insomnia

1. Create a new request collection.
2. `POST http://127.0.0.1:8000/auth/users/` to register.
3. `POST http://127.0.0.1:8000/auth/jwt/create/` to log in and copy the `access` token.
4. For protected requests, open the **Auth** tab, choose **Bearer Token**, and
   paste the access token.
5. Try `GET /api/menu-items/`, `POST /api/menu-items/`, `GET /api/bookings/`,
   `POST /api/bookings/`, etc.

## 8. Running the unit tests

```bash
python manage.py test
```

This runs model tests and API tests covering menu items, bookings
(including that a user only sees their own bookings), and user registration.

## Project structure

```
littlelemon/
├── manage.py
├── requirements.txt
├── Readme.txt
├── littlelemon/            # project settings, urls, wsgi/asgi
├── restaurant/              # app: models, serializers, views, urls, tests
├── templates/index.html     # static homepage
└── static/css/style.css
```
