# Local Development with Docker Compose

This guide describes how to run the backend locally using Docker Compose. The current `docker-compose.yml` only runs the `web` service and uses SQLite for storage; PostgreSQL is **not** started by the default stack.

## Prerequisites

- Docker Engine 20.10+ with the Compose plugin (`docker compose`).
- Git to clone the repository.

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/cdryampi/curriculum-backend.git
   cd curriculum-backend
   ```

2. Copy the environment template and edit it:

   ```bash
   cp .env.example .env
   ```

3. Build and start the container:

   ```bash
   docker compose up -d --build
   ```

4. Follow the container logs:

   ```bash
   docker compose logs -f web
   ```

   On the first run, the entrypoint `start.sh` runs the deployment pipeline (`pipeline.sh`), which applies migrations and seeds test data. On subsequent runs it only runs `migrate --noinput` and `collectstatic --noinput`.

5. Access the application:

   - Web/API: http://localhost:8000
   - Admin: http://localhost:8000/admin

## Common tasks

- Open a shell inside the container:

  ```bash
  docker compose exec web bash
  ```

- Run a Django management command:

  ```bash
  docker compose exec web python cv_backend/manage.py <command>
  ```

- Stop the stack:

  ```bash
  docker compose down
  ```

- Rebuild the image after dependency changes:

  ```bash
  docker compose build
  ```

## Storage and persistence

Three named volumes are mounted by `docker-compose.yml`:

- `app-data`: SQLite database and runtime data under `/app/cv_backend/data`.
- `media-data`: user uploads under `/app/cv_backend/media`.
- `static-data`: collected static files under `/app/cv_backend/static`.

If you change ownership or permissions:

```bash
docker compose exec web chmod -R 755 cv_backend/static/
docker compose exec web chmod -R 755 cv_backend/media/
```

## Switching to PostgreSQL

The default `docker-compose.yml` does not include a database service. To use PostgreSQL, set `DATABASE_URL` in `.env` (see `.env.example`) and add a `db` service to a personal `docker-compose.override.yml`. Do not commit the override file.

## Troubleshooting

- **App keeps restarting**: inspect `docker compose logs -f web`; most startup failures come from missing required env vars.
- **Stale data**: SQLite lives in the `app-data` volume. To reset, run `docker compose down -v` (this deletes **all** persisted data).
- **Permission errors on media/static**: see the `chmod` commands above.
