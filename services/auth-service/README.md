# Auth Service

FastAPI auth microservice for the TDMU mental health chatbot platform.

## Features
- Register, login, refresh, logout, me
- Refresh-token based session management
- Email verification and password reset
- Audit logging and login-attempt throttling
- Identity linking from `auth.users` to `user_mood.user_profiles.anonymous_user_id`
- PostgreSQL async via SQLAlchemy

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8005
```

## Main API surface
- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/refresh`
- `POST /api/v1/auth/logout`
- `GET /api/v1/auth/me`
- `GET /api/v1/sessions`
- `DELETE /api/v1/sessions/{session_id}`
- `DELETE /api/v1/sessions/revoke-all`
- `POST /api/v1/verification/send`
- `POST /api/v1/verification/confirm`
- `POST /api/v1/passwords/forgot`
- `POST /api/v1/passwords/reset`
- `POST /api/v1/passwords/change`

## Database assumptions
This service expects PostgreSQL with schema `auth` and schema `user_mood` available. The included Alembic migration creates the required `auth.*` tables and will also create a minimal `user_mood.user_profiles` row on first registration when downstream bootstrap is disabled.

## API Gateway integration
The service is intentionally exposed in a way that the existing API Gateway can proxy `/api/v1/auth/*` calls to this service. The gateway only needs an `AUTH_SERVICE_BASE_URL` and a thin forwarding client.
