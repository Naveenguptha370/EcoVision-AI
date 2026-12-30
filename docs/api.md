# EcoVision AI REST API Reference

Base prefix: `/api/v1` (Interactive OpenAPI docs available at `/docs`).

## Endpoints

| Method | Path | Auth | Description |
|---|---|---|---|
| GET | `/health` | Public | Database & model health status |
| GET | `/model/info` | Public | Active architecture & loaded-weights status |
| GET | `/categories` | Public | Canonical 10 waste categories |
| POST | `/auth/register` | Public | Register a new user account |
| POST | `/auth/login` | Public | Obtain JWT bearer token |
| POST | `/auth/logout` | Public | Client logout helper |
| GET | `/users/me` | User | Fetch current user profile |
| PATCH | `/users/me` | User | Update name or location |
| POST | `/classifications/predict` | Optional | Upload image for classification |
| POST | `/classifications/camera` | Optional | Classify captured camera frame |
| GET | `/classifications/{id}` | Public | Fetch single prediction |
| DELETE | `/classifications/{id}` | Owner/Admin | Delete prediction |
| POST | `/classifications/{id}/feedback` | Optional | Submit correctness feedback |
| GET | `/history` | Optional | Paginated classification history |
| GET | `/analytics/summary` | Optional | Real-data metrics & trends |
| GET | `/education/rules` | Public | Recycling guidance & warnings |
| GET | `/admin/overview` | Admin | System usage, model & dataset overview |
| GET | `/admin/users` | Admin | List registered users |
| PATCH | `/admin/users/{id}` | Admin | Update user role or active status |
