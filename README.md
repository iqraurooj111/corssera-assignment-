# Little Lemon Capstone Project 🍋

A Django + Django REST Framework backend for the Little Lemon restaurant, built as the back-end capstone project for the Meta Back-End Developer Professional Certificate.

The project includes:
- A static homepage served by Django
- A Menu API (CRUD)
- A Table Booking API (CRUD, user-scoped)
- MySQL database integration
- User registration & JWT authentication (Djoser + Simple JWT)
- Unit tests
- Full support for testing via the Insomnia REST client

---

## Tech Stack

- **Python 3.9+**
- **Django** — web framework, serves static homepage
- **Django REST Framework** — REST API layer
- **MySQL** — database
- **Djoser** — user registration/auth endpoints
- **djangorestframework-simplejwt** — JWT authentication

---

## 1. Requirements

- Python 3.9+
- MySQL server (local or remote)
- pip / virtualenv

---

## 2. Setup

```bash
# Clone the repo
git clone https://github.com/<your-username>/<your-repo>.git
cd littlelemon

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## 3. Configure the MySQL database

Create a database:

```sql
CREATE DATABASE littlelemon CHARACTER SET utf8mb4;
```

Set environment variables to match your MySQL setup:

```bash
export DB_NAME=littlelemon
export DB_USER=root
export DB_PASSWORD=yourpassword
export DB_HOST=localhost
export DB_PORT=3306
```

(Windows PowerShell: `$env:DB_NAME="littlelemon"`, etc.)

---

## 4. Migrate and create an admin user

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

---

## 5. Run the server

```bash
python manage.py runserver
```

- Homepage: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- API root: http://127.0.0.1:8000/api/

---

## 6. API Endpoints

| Endpoint | Method | Description | Auth Required |
|---|---|---|---|
| `/` | GET | Static homepage | No |
| `/admin/` | GET | Django admin | No (login page) |
| `/auth/users/` | POST | Register a new user | No |
| `/auth/users/me/` | GET | Current user details | Yes |
| `/auth/jwt/create/` | POST | Obtain access/refresh JWT tokens | No |
| `/auth/jwt/refresh/` | POST | Refresh an access token | No |
| `/api/categories/` | GET, POST | List / create categories | POST only |
| `/api/menu-items/` | GET, POST | List / create menu items | POST only |
| `/api/menu-items/<id>/` | GET, PUT, PATCH, DELETE | Manage a single menu item | Write ops only |
| `/api/bookings/` | GET, POST | List / create your table bookings | Yes |
| `/api/bookings/<id>/` | GET, PUT, PATCH, DELETE | Manage a single booking | Yes |

---

## 7. Testing with Insomnia

1. **Register:** `POST /auth/users/`
```json
   { "username": "john", "password": "StrongPass123", "re_password": "StrongPass123" }
```
2. **Log in:** `POST /auth/jwt/create/`
```json
   { "username": "john", "password": "StrongPass123" }
```
   Copy the returned `access` token.
3. **Authenticate requests:** In Insomnia's **Auth** tab, choose **Bearer Token** and paste the `access` token.
4. **Try it out:**
   - `GET /api/menu-items/`
   - `POST /api/menu-items/` with `{ "title": "Bruschetta", "price": 9.00 }`
   - `POST /api/bookings/` with `{ "name": "Table for two", "no_of_guests": 2, "booking_date": "2026-09-20T19:00:00Z" }`
   - `GET /api/bookings/`

---

## 8. Running the unit tests

```bash
python manage.py test
```

Covers model creation, menu item permissions, booking user-scoping, and user registration.

---

## Project Structure
