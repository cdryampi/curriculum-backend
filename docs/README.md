# CV Backend - Proyecto Django - Docs

Explicación de los modelos y su funcionamiento en el administrador de Django.

---

## Tabla de Contenidos

1. [Core](core.md)
2. [multimedia_manager](multimedia_manager.md)
3. [base_user](base_user.md)
4. [redes_sociales](images/redes_sociales.md)
5. GPT Actions: [gpt-actions.md](gpt-actions.md)

## Modulos principales

- `base_user`: usuario personalizado, perfil publico y PDF del curriculum.
- `core`: modelos compartidos y utilidades base.
- `education_and_skills`: educacion, categorias y habilidades.
- `experiencia_laboral`: experiencia profesional.
- `projects`: portfolio y proyectos.
- `services`: servicios mostrados por el frontend.
- `static_pages`: paginas estaticas editables desde el admin.
- `gpt_actions`: endpoints autenticados para integraciones con GPT Actions.

## Comandos de verificacion

Desde `cv_backend/`:

```bash
python manage.py check
python manage.py test
```
