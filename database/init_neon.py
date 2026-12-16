"""Initialize Neon (or any remote PostgreSQL) database using DATABASE_URL from .env."""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import psycopg

ROOT_DIR = Path(__file__).resolve().parents[1]


def main() -> None:
    load_dotenv(ROOT_DIR / ".env")
    database_url = os.getenv("DATABASE_URL", "").strip()
    if not database_url:
        print("[ERROR] 未找到 DATABASE_URL，請先在 .env 或環境變數中設定 Neon 連線字串。")
        sys.exit(1)

    schema_sql = (ROOT_DIR / "database" / "schema.sql").read_text(encoding="utf-8")
    seed_sql = (ROOT_DIR / "database" / "seed.sql").read_text(encoding="utf-8")

    with psycopg.connect(database_url) as conn:
        with conn.cursor() as cur:
            cur.execute(schema_sql)
            cur.execute(seed_sql)
        conn.commit()
    print("[OK] Neon 資料庫資料表與初始資料建立完成。")


if __name__ == "__main__":
    main()
