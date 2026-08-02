# 🚀 Changelog

## 0.2.1 — Suite de tests reforzada (Agosto 2026)

- **Tests de seguridad**: guard de `SECRET_KEY` en producción (subprocess), cadena
  de middleware, clickjacking, nosniff, referrer, cookies, límites de subida,
  scopes de throttle y autenticación Bearer.
- **Tests de validación de uploads**: tipos y tamaños de imagen (≤5 MB) y PDF (≤10 MB).
- **Tests de throttling**: contacto y gpt-actions devuelven 429 tras superar el límite.
- **Tests de CORS**: preflight permite solo origenes de la whitelist.
- **No-leak**: el endpoint de contacto no expone detalles internos de error al cliente.
- **Guard N+1**: bound de queries en `/base/userprofile/private/`; `get_public_profile`
  añade `prefetch_related` para `education__tags` y `skills__logo`.
- Total: **52 tests** (antes 24).

## 0.2.0 — Pack Optimización · Seguridad · Rendimiento (Agosto 2026)

### Seguridad
- `SECRET_KEY` obligatorio en producción: el proyecto lanza `ImproperlyConfigured`
  si falta con `DEBUG=False` (se elimina el fallback inseguro).
- Headers de seguridad en producción: `SECURE_SSL_REDIRECT`, HSTS (1 año,
  subdominios, preload), `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`,
  `SESSION_COOKIE_SAMESITE='Lax'`, `X-Frame-Options: DENY`,
  `SECURE_CONTENT_TYPE_NOSNIFF`, `SECURE_REFERRER_POLICY`,
  `SECURE_CROSS_ORIGIN_OPENER_POLICY`.
- Límites de subida: `DATA_UPLOAD_MAX_MEMORY_SIZE` / `FILE_UPLOAD_MAX_MEMORY_SIZE`
  (2.5 MB).
- Uploads: `MediaFile` valida tamaño (≤ 5 MB) y `DocumentFile` valida extensión
  PDF + tamaño (≤ 10 MB).
- Contacto: no se exponen detalles internos de error al cliente; se loguean.
- Throttle `gpt-actions` (120/hour) en las vistas CRUD de GPT Actions.

### Rendimiento
- `django.middleware.gzip.GZipMiddleware` activo.
- `CONN_MAX_AGE=60` (reutilización de conexiones PostgreSQL).
- `get_public_profile()` con `select_related`/`prefetch_related` para eliminar N+1
  en el perfil público.
- Gunicorn: 2 workers × 4 threads, timeout 120s, access log (configurable vía env).
- Bloque `LOGGING` en settings (console + `django.request`).

### Dependencias
- `requirements.txt` reducido a dependencias de primer nivel (pip resuelve el
  resto). Eliminados leftovers de celery (`amqp`, `billiard`, `kombu`, `vine`,
  `django-celery-results`, `click-*`), `matplotlib`, `numpy`, `reportlab`,
  `CairoSVG`, `svglib`, `lxml`, `ipython`, `prompt-toolkit`, `Pygments`,
  `requests` (no usado directamente) y `drf_spectacular` (duplicado no usado de
  `drf_yasg`).
- CI (`django.yml`): desactiva `SECURE_SSL_REDIRECT` y cookies Secure para que los
  tests HTTP pasen.

### Documentación
- Añadido `SECURITY.md` y `.env.example`.
- `AGENTS.md` raíz y backend actualizados.

## Versión 0.1.5

## ✅ Cambios en esta versión:

- Configuración de Swagger y redocs en `settings.py`.
- index.html en la carpeta `templates` para mostrar el proyecto.

## 🛠️ Mejoras y Fixes:

- Se resolvió el de las rutas del Dockerfile.
- Se eliminó los ficheros fantasmas de las carpetas `migrations` y `__pycache__`.

## lista de tareas completadas de la versión 0.1:

- [x] Ver si funciona el CORS en producción.
- [x] Agregar más pruebas unitarias.
- [x] Agregar más pruebas de integración.
- [x] probar el despliegue en Railway.
- [x] eliminar Celery del proyecto.
- [x] hacer vistas privadas de las páginas estadísticas para los usuarios autenticados.
- [x] corregir los test de github actions.
