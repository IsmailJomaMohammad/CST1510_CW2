"""
make_data.py - Create sample student data and save it as DATA/raw.csv.

Run it:  python make_data.py
"""

import random
from pathlib import Path

import pandas as pd

# ---- Settings: the only part you change for your own data -------------------

FIRST_NAMES = [
    "Aisha", "Omar", "Sara", "Yusuf", "Fatima", "Hamad", "Mariam", "Khalid",
    "Noor", "Rashid", "Layla", "Zayed", "Hind", "Saeed", "Amna", "Majid",
    "Reem", "Tariq", "Dana", "Faisal",
]
LAST_NAMES = [
    "Khan", "Ali", "Ahmed", "Hassan", "Saleh",
    "Mansoor", "Nasser", "Karim", "Rahman", "Farouk",
]
SUBJECTS = ["Maths", "English", "Science", "Computing", "History"]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"

# ---- The functions ------------------------------------------------------------


def make_students():
    """Make 20 student names by joining a first name and a last name."""
    names = []
    for i, first in enumerate(FIRST_NAMES):
        last = LAST_NAMES[(i * 3) % len(LAST_NAMES)]
        names.append(f"{first} {last}")
    return names


def make_table(names, subjects):
    """Make one row per student per subject, with a random mark."""
    random.seed(1510)  # same marks every time you run it
    rows = []
    student_id = 1
    for name in names:
        level = random.randint(55, 85)  # how strong this student is overall
        for subject in subjects:
            mark = level + random.randint(-15, 15)
            mark = max(35, min(100, mark))  # keep it between 35 and 100
            rows.append({
                "student_id": student_id,
                "name": name,
                "subject": subject,
                "mark": mark,
            })
        student_id += 1  # moved out: one id per student
    return pd.DataFrame(rows)


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    table = make_table(make_students(), SUBJECTS)
    print(table.head())
    save_data(table, RAW_FILE)