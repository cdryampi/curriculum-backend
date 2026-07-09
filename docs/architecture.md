# Backend architecture

This document describes the high-level architecture of `curriculum-backend`. It is the entry point for agents and humans who need a quick mental model before reading the code.

## Stack

- **Language / runtime:** Python 3.10+
- **Framework:** Django 5.0 + Django REST Framework
- **Database:** SQLite by default (file at `cv_backend/data/db.sqlite3`); PostgreSQL is supported when `DATABASE_URL` is provided.
- **API docs:** `drf_yasg` (Swagger UI at `/swagger/`, ReDoc at `/redoc/`, raw schema at `/swagger.json` and `/swagger.yaml`). `drf_spectacular` is installed but not used for the main schema.
- **Auth:** DRF token authentication and Django session authentication. Public endpoints use `AllowAny` explicitly.
- **Admin:** `jazzmin` for a themed Django admin.
- **Deployment:** Gunicorn behind Dokploy, with persistent volumes for SQLite, media and static files (see `DOKPLOY.md`).

## Process and request flow

1. `Dockerfile` builds the image and copies the repository into `/app`.
2. `start.sh` runs `pipeline.sh` on first boot and starts Gunicorn.
3. `pipeline.sh` applies migrations, runs `collectstatic`, fixes permissions, and calls `post_deploy.py` (which seeds users/permissions if missing).
4. Gunicorn serves `cv_backend.wsgi:application` on port `8000`.

## Apps and URL map

The URL configuration lives in `cv_backend/cv_backend/urls.py`.

| URL prefix            | App                     | Responsibility                                                   |
|-----------------------|-------------------------|------------------------------------------------------------------|
| `/`                   | `core`                  | Index page and token auth helper.                                |
| `/admin/`             | Django admin            | Admin UI, themed with Jazzmin.                                   |
| `/ckeditor5/`         | `django_ckeditor_5`     | File upload endpoint used by CKEditor 5.                         |
| `/services/`          | `services`              | Services shown on the frontend (max 4 active).                   |
| `/base/`              | `base_user`             | Custom user, public profile, SEO, resume PDF.                    |
| `/social/`            | `redes_sociales`        | Social profile links for the public profile.                     |
| `/static_pages/`      | `static_pages`          | Admin-managed static content.                                    |
| `/laboral_experience/`| `experiencia_laboral`   | Work experience records (visibility flag, tags).                 |
| `/education_and_skills/` | `education_and_skills` | Education, skills, courses, skill filtering and pagination.     |
| `/coments/`           | `coment`                | Registered and guest comments (in development).                 |
| `/portfolio/`         | `projects`              | Portfolio projects (ordered, with media and tags).               |
| `/accounts/`          | `django.contrib.auth`   | Standard login/logout views.                                     |
| `/email_service/`     | `email_service`         | Contact form endpoint, throttled by DRF `contact` scope.         |
| `/gpt-actions/`       | `gpt_actions`           | Bearer-token authenticated CRUD for GPT Actions integration.     |
| `/swagger/`, `/redoc/`, `/swagger.json`, `/swagger.yaml` | `drf_yasg` | API documentation. |
| `/media/`, `/static/` | `django.views.static`   | Direct media and static serving (no object storage in dev).      |

## Public profile scoping

Many endpoints return data for the **public profile** selected by `PUBLIC_PROFILE_USERNAME` in `settings.py`. Helpers live in `cv_backend/core/public_profile.py` and are reused by apps such as `base_user`, `education_and_skills`, `experiencia_laboral`, `projects`, `services`, and `redes_sociales`. When extending those apps, scope new views and querysets through the public profile helper to keep public/private boundaries consistent.

## GPT Actions contract

GPT Actions endpoints live under `/gpt-actions/`, require authentication (`Authorization: Bearer <token>`), and have a dedicated OpenAPI document at `docs/gpt-actions-openapi.yaml`. The serializer fields exposed there are intentionally narrower than the admin serializers and **must not** include media uploads, admin-only fields, comments, contact endpoints, or unrelated app data.

## Settings highlights

- `SECRET_KEY`, `DEBUG`, `URL_SERVER`, `ALLOWED_HOSTS`, `PUBLIC_PROFILE_USERNAME`: required in production.
- `CORS_ALLOWED_ORIGINS`, `CORS_ALLOW_ALL_ORIGINS`, `CSRF_TRUSTED_ORIGINS`: tighten in production.
- `REST_FRAMEWORK.DEFAULT_AUTHENTICATION_CLASSES`: token + session.
- `REST_FRAMEWORK.DEFAULT_PERMISSION_CLASSES`: `IsAuthenticated` by default. Endpoints that should be public must opt out explicitly.
- `REST_FRAMEWORK.DEFAULT_THROTTLE_RATES.contact`: rate limit for the contact endpoint.
- `EMAIL_*`: SMTP credentials for the contact endpoint.
- `DATABASE_URL` / `DB_DIR`: database selection.

See `cv_backend/cv_backend/settings.py` for the full list.

## Local development

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r cv_backend/requirements.txt
cp .env.example .env
cd cv_backend
python manage.py migrate
python manage.py check
python manage.py test
python manage.py runserver
```

If native dependencies such as `pycairo` are not available, use Docker Compose instead:

```bash
docker compose up -d --build
docker compose logs -f web
```

## Deployment

- Docker image built from `Dockerfile` at the repository root.
- Dokploy reads `dokploy.yaml` and pulls required environment variables.
- Persistent volumes: `app-data` (SQLite + runtime), `media-files`, `static-files`.
- Health check: `GET /admin/login/` with a 30 s initial delay.
- See `DOKPLOY.md` for the full deployment guide.

## Testing and CI

- Tests live next to each app under `cv_backend/<app>/tests/`.
- `python manage.py test` is the canonical entry point.
- The GitHub Actions workflow in `.github/workflows/django.yml` installs dependencies, runs `python manage.py check`, applies migrations, and runs `python manage.py test` on every push and pull request.

## Where to start reading the code

- `cv_backend/cv_backend/settings.py` and `urls.py` for the global picture.
- `cv_backend/core/public_profile.py` to understand the public-profile helper.
- `cv_backend/gpt_actions/` for the strictest API contract in the project.
- `cv_backend/email_service/` for a good example of a throttled, public, non-DRF-default endpoint.
