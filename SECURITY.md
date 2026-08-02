# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it
responsibly instead of opening a public issue:

- **Email**: usa el formulario de contacto del sitio (`https://yampi.eu`)
  indicando el repositorio afectado y una descripción del problema.
- **No** publiques detalles de la vulnerabilidad en issues, PRs o redes sociales
  hasta que se haya aplicado una corrección.

## Modelo de seguridad

- **Autenticación**: los endpoints de administración y CRUD requieren
  autenticación (`SessionAuthentication` para el admin, `TokenAuthentication`
  para la API). Los endpoints de GPT Actions requieren
  `Authorization: Bearer <token>`.
- **Permisos**: por defecto DRF exige `IsAuthenticated`. Los endpoints públicos
  están explícitamente marcados como `AllowAny` (perfil, CV, listados de
  educación/experiencia, etc.).
- **CORS**: whitelist de origenes configurada vía `.env`
  (`CORS_ALLOWED_ORIGINS`); sin `CORS_ALLOW_ALL` en producción.
- **Throttling**: `contact` (5/hora) y `gpt-actions` (120/hora), configurables.
- **Secretos**: `SECRET_KEY` es obligatorio cuando `DEBUG=False` (el proyecto
  falla al arrancar si falta). Los secretos se inyectan por variables de entorno.

## Hardening aplicado (producción, DEBUG=False)

- `SECURE_SSL_REDIRECT` (HTTPS obligatorio), HSTS con subdominios y preload.
- Cookies `Secure`, `HttpOnly`, `SameSite=Lax`.
- `X-Frame-Options: DENY`, `Content-Type: nosniff`, `Referrer-Policy`.
- Límites de subida: imágenes ≤ 5 MB (jpg/jpeg/png/gif), documentos ≤ 10 MB (PDF).
- Los errores del formulario de contacto no exponen detalles internos (se loguean).

## Datos

- No se permite subir ejecutables ni tipos de archivo no permitidos.
- Los ficheros en `media/` se sirven únicamente por el propio backend detrás de HTTPS.

## Prácticas de desarrollo

- No commitees `.env`, claves API, tokens ni credenciales (ver `.gitignore`).
- Documenta cualquier cambio de seguridad en el `CHANGELOG.md`.
