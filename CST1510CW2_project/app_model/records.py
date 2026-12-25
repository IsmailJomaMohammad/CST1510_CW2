"""
records.py - Read and change the rows in the records table.
"""

import pandas as pd

TABLE = "records"


def get_all_records(conn):
    """Return every row as a pandas table."""
    return pd.read_sql_query(f"SELECT * FROM {TABLE}", conn)


def count_records(conn):
    """Return how many rows there are."""
    cursor = conn.cursor()
    cursor.execute(f"SELECT COUNT(*) FROM {TABLE}")
    return cursor.fetchone()[0]


def get_columns(conn):
    """Return the column names, without row_id."""
    df = get_all_records(conn)
    return [c for c in df.columns if c != "row_id"]


def check_column(conn, column):
    """Stop the program if the column is not a real column of the table."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text):
    """Return the rows where the column contains the text."""
    check_column(conn, column)
    df = get_all_records(conn)
    matches = df[column].astype(str).str.contains(
        text, case=False, na=False, regex=False
    )
    return df[matches]


def add_record(conn, values):
    """Add one row. values is a dict of column name and value."""
    for column in values:
        check_column(conn, column)

    columns = ", ".join(values.keys())
    marks = ", ".join("?" for _ in values)
    cursor = conn.cursor()
    cursor.execute(
        f"INSERT INTO {TABLE} ({columns}) VALUES ({marks})",
        list(values.values()),
    )
    conn.commit()


def update_record(conn, row_id, column, new_value):
    """Change one value. Returns True if a row was changed."""
    check_column(conn, column)
    cursor = conn.cursor()
    cursor.execute(
        f"UPDATE {TABLE} SET {column} = ? WHERE row_id = ?",
        (new_value, row_id),
    )
    conn.commit()
    return cursor.rowcount > 0


def delete_record(conn, row_id):
    """Delete one row. Returns True if a row was deleted."""
    cursor = conn.cursor()
    cursor.execute(f"DELETE FROM {TABLE} WHERE row_id = ?", (row_id,))
    conn.commit()
    return cursor.rowcount > 0