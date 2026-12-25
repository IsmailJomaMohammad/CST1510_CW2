"""
load_data.py - Week 10: read DATA/raw.csv and save it in the database.

Run it:  python load_data.py
"""

from pathlib import Path

import pandas as pd

from app_model.db import connect_database

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"
TABLE = "records"


def load_csv(path):
    """Read the CSV file into a pandas table."""
    return pd.read_csv(path)


def save_to_database(df, conn):
    """Save the table in the database. Replaces it if it is already there."""
    cursor = conn.cursor()
    cursor.execute(f"DROP TABLE IF EXISTS {TABLE}")

    # row_id numbers itself, so rows added later get an id too
    cursor.execute(
        f"""
        CREATE TABLE {TABLE} (
            row_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            name TEXT,
            subject TEXT,
            mark INTEGER
        )
        """
    )
    conn.commit()

    df.to_sql(TABLE, conn, if_exists="append", index=False)
    print(f"Saved {len(df)} rows to the {TABLE} table")


if __name__ == "__main__":
    conn = connect_database()
    save_to_database(load_csv(RAW_FILE), conn)
    conn.close()