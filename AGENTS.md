# AGENTS.md

## Project scope

This repository contains the Django / Django REST Framework backend for the CV project. Agents working here must only modify files inside `curriculum-backend/` unless the user explicitly requests changes in another repository.

## Development rules

- Do not modify `frontend/` (specifically `curriculum-frontend/`) files.
- Keep changes focused and minimal.
- Prefer small, reviewable pull requests.
- Do not commit secrets, tokens, API keys, credentials, database dumps, local `.env` values, or generated private files.
- Do not commit virtual environments, SQLite databases, uploaded media, generated static files, or local logs.
- Do not change public API behavior unless the task explicitly requires it.
- Do not perform broad refactors unrelated to the task.
- Follow the existing Django app structure and naming conventions.
- Add tests for security-sensitive behavior.
- Run the backend test/check commands before opening a PR when possible.

## Useful commands

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r cv_backend/requirements.txt
cd cv_backend
python manage.py migrate
python manage.py check
python manage.py test
python manage.py runserver
```

Docker Compose is also available from the repository root:

```bash
docker compose up -d
docker compose logs -f web
```

If local dependency installation fails on packages such as Cairo bindings, prefer Docker Compose for verification before changing dependencies.

## Django / DRF conventions

- Keep authentication and permission logic explicit.
- Use serializers to whitelist editable fields.
- Never trust client-provided ownership fields such as `user`, `profile`, or `user_profile`.
- Scope querysets by the authenticated user when exposing private resources.
- Return 404 for resources outside the authenticated user's scope.
- Keep OpenAPI schemas accurate and stable when adding API endpoints.
- Keep migrations intentional and review model changes carefully before running them.

## GPT Actions integration conventions

- GPT Actions endpoints must live under `/gpt-actions/`.
- GPT Actions endpoints must require authentication.
- GPT Actions endpoints must accept `Authorization: Bearer <token>`.
- GPT Actions serializers must expose only fields that ChatGPT is allowed to edit.
- GPT Actions endpoints must not expose media upload fields, admin-only fields, authentication endpoints, comments, contact/email endpoints, or unrelated app data.
- Use clear and stable OpenAPI `operationId` values.

## Environment notes

The default local database is SQLite under `cv_backend/data/` when `DATABASE_URL` is not configured. Production normally uses `https://backend.yampi.eu` as `URL_SERVER` and allows the frontend origins configured in `settings.py`.
