"""Initialize and seed the EcoVision AI database."""

from backend.app.db.database import SessionLocal, init_db
from backend.app.db.seed import seed_database


def main() -> None:
    init_db()
    with SessionLocal() as db:
        seed_database(db)
    print("EcoVision AI database initialized and seeded.")


if __name__ == "__main__":
    main()
