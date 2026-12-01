from pathlib import Path

# Define the root directory of the package
ROOT_DIR = Path(__file__).parent.parent.parent

# Define the directory for database
DATABASE_DIR = ROOT_DIR / "database"

STATIC_DATA_TABLE = ROOT_DIR / "static_data" / "table.csv"