# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in **EcoVision AI**, please **do not** open a public issue with exploit details.

Instead, report it privately via GitHub Security Advisories or contact the repository owner directly with:

- A clear description of the vulnerability
- Steps to reproduce
- Potential impact
- Any suggested remediation

## Security Practices in EcoVision AI

- Passwords are hashed using PBKDF2-HMAC-SHA256 with per-user salts (via `hashlib`/`passlib`-compatible design).
- JWT tokens are signed with `SECRET_KEY` from environment variables.
- File uploads validate MIME type, file signature (magic bytes), and maximum size.
- Administrative routes are protected with role-based access control (`admin` role required).
- Secrets and credentials must never be committed to Git.
