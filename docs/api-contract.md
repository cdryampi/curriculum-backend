# API contract consumed by the frontend

This document is the source of truth for the HTTP endpoints that the React frontend at `cdryampi/curriculum-frontend` uses. It is intentionally curated, not auto-generated. Update it whenever an endpoint used by the frontend changes path, method, payload, or visibility.

## Base URL

- Production: `https://backend.yampi.eu`
- Local development: `http://localhost:8000`

Both are configured in the frontend via `VITE_API_BASE_URL` (see `curriculum-frontend/.env` and `curriculum-frontend/src/config.js`).

## Authentication

All `*_private` endpoints require a DRF token. The frontend stores it client-side and sends it on each request:

```
Authorization: Token <token>
```

`/static_pages/<slug>/` and `/email_service/enviar-correo/` are public and do not require authentication. The remaining endpoints marked `public` (without the `_private` suffix and without `private/` in the path) are also public on the backend but should be reviewed before relying on the response shape in production.

## Endpoints

| Method | Path                                              | Used by (frontend function)              | Auth      | Notes                                                                 |
|--------|---------------------------------------------------|------------------------------------------|-----------|-----------------------------------------------------------------------|
| GET    | `/static_pages/private/`                          | `fetchStaticPages`                       | Required  | Returns the list of admin-managed static pages.                       |
| GET    | `/static_pages/<slug>/`                           | `fetchStaticPage`                        | Public    | Single static page lookup.                                            |
| GET    | `/social/private/`                                | `fetchSocialLinks`                       | Required  | Social profile links for the public profile.                          |
| GET    | `/base/userprofile/private/`                      | `fetchUserProfile`                       | Required  | Public CV profile data.                                               |
| GET    | `/base/userprofile/pdf/`                          | `fetchUserPDF`                           | Public    | Streams the PDF resume.                                               |
| GET    | `/education_and_skills/skill_list/`               | `fetchSkills`                            | Public    | Full skill list. Not currently rendered in the UI.                    |
| GET    | `/education_and_skills/education_list_private/`   | `fetchEducationList`                     | Required  | Education entries for the public profile.                             |
| GET    | `/laboral_experience/laboral_experience_list_private/` | `fetchLaboralExperience`             | Required  | Work experience entries.                                              |
| GET    | `/education_and_skills/skill_list_category/<slug>/` | `fetchSkillFilter`                     | Public    | Skills filtered by category slug.                                     |
| GET    | `<pagination URL from skill_list_category>`       | `fetchSkillFilterNextPrev`               | Public    | Pass-through helper for paginated skill responses.                    |
| GET    | `/portfolio/private/`                             | `fetchPortfolioList`                     | Required  | Portfolio projects.                                                   |
| GET    | `/services/private/`                              | `fetchServicesList`                      | Required  | Services shown on the home page.                                      |
| POST   | `/email_service/enviar-correo/`                   | `sendEmailService`                       | Public    | Throttled by `CONTACT_THROTTLE_RATE` (default `5/hour`).              |

## Request and response shapes

The frontend treats responses as opaque JSON and reads only a small set of fields per endpoint. When changing serializers, keep at least these fields stable:

- `/static_pages/private/` and `/static_pages/<slug>/`: `slug`, `title`, optional `content`.
- `/social/private/`: list of `{ network, url, icon? }`.
- `/base/userprofile/private/`: full user profile object as rendered by the home page.
- `/education_and_skills/education_list_private/`: list of education entries.
- `/laboral_experience/laboral_experience_list_private/`: list of experience entries.
- `/education_and_skills/skill_list_category/<slug>/`: skills with pagination links (next/previous) consumed by `fetchSkillFilterNextPrev`.
- `/portfolio/private/`: list of portfolio projects.
- `/services/private/`: list of services (UI shows up to 4).
- `/email_service/enviar-correo/`: accepts `{ name, email, message }`; returns the same shape the DRF view returns (no frontend assumption beyond a 2xx status).

If a serializer change is unavoidable, update this document in the same PR.

## Errors and loading states

The frontend handles three states for every list endpoint: loading (skeleton), error (retry button), and empty (no items). The contact endpoint additionally shows success and error toasts. When introducing a new endpoint, follow the same pattern in the corresponding component under `curriculum-frontend/src/components/`.

## Where to find the canonical schema

- Swagger UI: `https://backend.yampi.eu/swagger/`
- ReDoc: `https://backend.yampi.eu/redoc/`
- Raw schema: `https://backend.yampi.eu/swagger.json` and `https://backend.yampi.eu/swagger.yaml`

These schemas are generated by `drf_yasg` from the live views and may include endpoints that are not consumed by the frontend. This document is the curated subset.

## CORS

The frontend origin must be listed in `CORS_ALLOWED_ORIGINS` (or `CORS_ALLOW_ALL_ORIGINS=True` in development). See `cv_backend/cv_backend/settings.py` and `.env.example` for the current values.
