# Troubleshooting Guide

- **Webcam permission denied / unavailable:** Browsers require `https://` or `http://localhost` for `getUserMedia`. Check site permissions in your browser settings.
- **CORS error in browser console:** Ensure your frontend origin (e.g., `http://localhost:5173`) is listed in `CORS_ORIGINS` in `.env`.
- **Demo Baseline Mode banner shown:** No trained checkpoint exists at `MODEL_PATH`. Follow `ml/models/README.md` to train and place a `.pt` checkpoint.
- **Upload rejected (`invalid_image`):** Only valid JPEG, PNG, and WebP images under `MAX_UPLOAD_SIZE_MB` with matching magic bytes are accepted.
