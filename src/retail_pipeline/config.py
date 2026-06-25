from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR
OUTPUT_DIR = ROOT_DIR / "outputs"
LOG_DIR = ROOT_DIR / "logs"
DB_PATH = ROOT_DIR / "retail_sales.db"
SALES_PATH = DATA_DIR / "sales_data.csv"
PRODUCTS_PATH = DATA_DIR / "products.csv"
STORES_PATH = DATA_DIR / "stores.csv"
QUERY_PATH = ROOT_DIR / "src" / "retail_pipeline" / "queries.sql"
