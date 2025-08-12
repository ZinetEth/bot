import os
import shutil
from pathlib import Path
import subprocess

# Paths
BASE_DIR = Path(__file__).resolve().parent
APPS_DIR = BASE_DIR / "apps"
DB_PATH = BASE_DIR / "db.sqlite3"

# App folders to clean
APP_NAMES = [
    "CustomUser", "mlm", "shares", "kyc", "tokens",
    "payments", "staff_portal", "telegram", "miniapp"
]

def delete_migrations(app_name):
    migrations_dir = APPS_DIR / app_name / "migrations"
    if migrations_dir.exists():
        print(f"Cleaning migrations in {app_name}...")
        for file in migrations_dir.glob("*.py"):
            if file.name != "__init__.py":
                file.unlink()
        for pyc in migrations_dir.glob("*.pyc"):
            pyc.unlink()

def main():
    # 1. Delete db.sqlite3
    if DB_PATH.exists():
        print("Deleting existing database...")
        DB_PATH.unlink()
    
    # 2. Clean migrations
    for app in APP_NAMES:
        delete_migrations(app)
    
    # 3. Run makemigrations and migrate
    print("Rebuilding migrations...")
    subprocess.run(["python", "manage.py", "makemigrations"])
    subprocess.run(["python", "manage.py", "migrate"])
    
    # 4. Prompt to create superuser
    print("\n✅ Done! You can now create a superuser:")
    subprocess.run(["python", "manage.py", "createsuperuser"])

if __name__ == "__main__":
    main()
