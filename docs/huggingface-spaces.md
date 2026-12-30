# Deploying to Hugging Face Spaces

1. Create a new Space and select **Docker** as the Space SDK.
2. Push this repository (or configure `Dockerfile` targeting `backend.app.main:app` on port `7860` by overriding `CMD`).
3. Set Space **Secrets** for `SECRET_KEY` and optional `DATABASE_URL` / `INITIAL_ADMIN_*`.
4. Point the Vercel frontend's `VITE_API_BASE_URL` to your Space URL ending in `/api/v1`.
