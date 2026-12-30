# Security & Ethics Overview

- **Password Security:** PBKDF2-HMAC-SHA256 with random 128-bit salt and constant-time digest comparison.
- **Upload Safety:** MIME type validation, file magic-byte checks (JPEG/PNG/WebP), strict size limit (`MAX_UPLOAD_SIZE_MB`), and full Pillow decode verification.
- **Access Control:** JWT authentication and `require_admin` RBAC dependency guarding admin endpoints.
- **Model Integrity:** Explicitly warns users when no trained PyTorch checkpoint is loaded (`model_loaded=False`) and flags low-confidence or close-margin predictions.
