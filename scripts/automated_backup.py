import zipfile
from pathlib import Path
from datetime import datetime

PROJECT_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = PROJECT_DIR / "backups"

BACKUP_DIR.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_file = BACKUP_DIR / f"wisecow_backup_{timestamp}.zip"

excluded = {".git", "backups", "__pycache__", "tls"}

with zipfile.ZipFile(backup_file, "w", zipfile.ZIP_DEFLATED) as backup:
    for file in PROJECT_DIR.rglob("*"):
        if not file.is_file():
            continue

        relative_path = file.relative_to(PROJECT_DIR)

        if any(part in excluded for part in relative_path.parts):
            continue

        backup.write(file, relative_path)

print(f"Backup completed successfully: {backup_file}")
print(f"Backup size: {backup_file.stat().st_size} bytes")
