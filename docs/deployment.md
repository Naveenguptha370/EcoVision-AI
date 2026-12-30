# Deployment Guide

## Docker Compose (Local / VM)

```bash
cp .env.example .env
# Edit SECRET_KEY and optional INITIAL_ADMIN_* values
docker compose up --build
```

- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000`
- OpenAPI docs: `http://localhost:8000/docs`

## Cloud Hosting Options

- **Backend API:** Render, Railway, Fly.io, or Hugging Face Spaces (Docker SDK) using `docker/backend.Dockerfile`. Set `DATABASE_URL` (PostgreSQL recommended), `SECRET_KEY`, and `CORS_ORIGINS`.
- **Frontend SPA:** Vercel or Netlify with root directory `frontend`, build command `npm run build`, output `dist`, and environment variable `VITE_API_BASE_URL`.
