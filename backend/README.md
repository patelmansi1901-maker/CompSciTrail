# CompSciTrail backend foundation

- `config/` contains the starter Django settings and ASGI/WSGI entry points.
- `apps/public_site/` is the public website app.
- `apps/curriculum/` is the curriculum API/domain app.

The existing repository already has a separate Django project at its root. This scaffold is isolated under `backend/` and is not wired into that existing billing application. Configure secrets and production settings before deployment.
