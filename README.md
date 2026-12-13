# Ango ✈️ Pack. Plan. Fly.

Ango is a travel planner web application. Users can plan their trips, organize a day-by-day itinerary, keep a packing checklist and track their travel budget, all in one place.

This project is my graduation thesis. The backend is built with Django REST Framework; the Angular frontend is in progress.

## Features

- **Accounts:** registration, token-based login and logout, profile editing, password change
- **Trips:** create, view, edit and delete trips; filter upcoming and past trips; search by destination
- **Daily plan:** activities per trip with date, time, location, category (flight, food, stay, transfer, sightseeing, other) and optional cost
- **Packing list:** items per trip, grouped by category, with quantity and a packed checkbox
- **Budget:** expenses per trip, with automatically calculated total spent and remaining budget
- **Computed trip data:** trip duration, days until the trip, packing progress, flight/stay booked status
- **Security:** each user can only see and change their own data; password strength validation; unique emails

## Tech stack

- **Backend:** Python 3.13, Django 5.2 LTS, Django REST Framework
- **Authentication:** DRF Token Authentication
- **Database:** PostgreSQL (Docker), SQLite (local development)
- **Containerization:** Docker, Docker Compose
- **Testing:** Django / DRF `APITestCase` (29 tests)
- **Frontend:** Angular (in progress)

## Project structure

```
moj prvenac/
├── backend/
│   ├── config/          # Django project settings and main URLs
│   ├── trips/           # trips, activities, packing items, expenses
│   ├── users/           # registration, profile, password change, logout
│   ├── Dockerfile
│   ├── manage.py
│   └── requirements.txt
├── docker-compose.yml
└── README.md
```

## Running with Docker (recommended)

Requirements: [Docker Desktop](https://www.docker.com/products/docker-desktop/)

```bash
docker compose up --build
```

The API is available at http://127.0.0.1:8000/api/

To create an admin user:

```bash
docker compose exec backend python manage.py createsuperuser
```

The admin panel is available at http://127.0.0.1:8000/admin/

To stop the containers (data is kept in a Docker volume):

```bash
docker compose down
```

## Running locally (for development)

Requirements: Python 3.13

```bash
cd backend
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Without the PostgreSQL environment variables, the app uses a local SQLite database.

## Running tests

```bash
cd backend
python manage.py test
```

## Environment variables

| Variable | Description | Default |
|---|---|---|
| `DJANGO_SECRET_KEY` | Django secret key | development key (never use in production) |
| `DJANGO_DEBUG` | Debug mode (`True` / `False`) | `True` |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed hosts | `localhost,127.0.0.1` |
| `POSTGRES_DB` | Database name (if set, PostgreSQL is used) | not set → SQLite |
| `POSTGRES_USER` | Database user | |
| `POSTGRES_PASSWORD` | Database password | |
| `POSTGRES_HOST` | Database host | `db` |
| `POSTGRES_PORT` | Database port | `5432` |

## API

All endpoints except registration and login require a token in the request header:

```
Authorization: Token <your_token>
```

### Accounts

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/register/` | Create an account |
| POST | `/api/login/` | Log in, returns a token |
| POST | `/api/logout/` | Log out (deletes the token) |
| GET, PATCH | `/api/me/` | View or edit the current user's profile |
| POST | `/api/me/password/` | Change password |

### Trips

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/trips/` | List or create trips |
| GET, PUT, PATCH, DELETE | `/api/trips/<id>/` | View, edit or delete a trip |
| GET | `/api/trips/<id>/activities/` | Activities of a trip |
| GET | `/api/trips/<id>/packing-items/` | Packing items of a trip |
| GET | `/api/trips/<id>/expenses/` | Expenses of a trip |

Query parameters for `GET /api/trips/`:

- `status=upcoming` or `status=past`
- `search=<text>` (case-insensitive search by destination)

### Activities, packing items, expenses

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/activities/` | List or create activities |
| GET, PUT, PATCH, DELETE | `/api/activities/<id>/` | View, edit or delete an activity |
| GET, POST | `/api/packing-items/` | List or create packing items |
| GET, PUT, PATCH, DELETE | `/api/packing-items/<id>/` | View, edit or delete a packing item |
| GET, POST | `/api/expenses/` | List or create expenses |
| GET, PUT, PATCH, DELETE | `/api/expenses/<id>/` | View, edit or delete an expense |

## Author

Anđela Đurđević

