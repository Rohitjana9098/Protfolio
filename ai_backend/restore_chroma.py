
import hashlib
import urllib.request
import zipfile
from pathlib import Path

DATABASE_URL = (
    "https://github.com/Rohitjana9098/Protfolio/"
    "releases/download/v1.0.0/chroma_db.zip"
)

EXPECTED_SHA256 = (
    "2a83871e2388966cc728dcba700bf9a9ecb4f3320e691358027db1118bd0c9bb"
)

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "chroma_db"
ZIP_PATH = BASE_DIR / "chroma_db.zip"


def restore_database():
    # Skip downloading if the database already exists.
    if (DB_DIR / "chroma.sqlite3").exists():
        print("ChromaDB already exists. Skipping download.")
        return

    print("Downloading ChromaDB backup...")

    urllib.request.urlretrieve(DATABASE_URL, ZIP_PATH)

    # Verify the downloaded archive.
    sha256 = hashlib.sha256(ZIP_PATH.read_bytes()).hexdigest()

    if sha256 != EXPECTED_SHA256:
        raise RuntimeError("ChromaDB ZIP checksum verification failed.")

    print("Checksum verified.")

    DB_DIR.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(ZIP_PATH, "r") as archive:
        for member in archive.infolist():
            destination = (DB_DIR / member.filename).resolve()

            if not destination.is_relative_to(DB_DIR.resolve()):
                raise RuntimeError("Unsafe path found in ZIP archive.")

        archive.extractall(DB_DIR)

    ZIP_PATH.unlink()

    if not (DB_DIR / "chroma.sqlite3").exists():
        raise RuntimeError("ChromaDB database file was not restored.")

    print("ChromaDB restored successfully.")


if __name__ == "__main__":
    restore_database()
