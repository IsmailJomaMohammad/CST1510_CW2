# Student Results Portal

A Streamlit web app for CST1510 Coursework 2. Students register and log in, then view, search, chart, add, edit and delete student marks stored in a SQLite database. There is also a page where you can ask an AI questions about the data.

Author: Ismail , M0550814

## Features

- Register and log in. Passwords are hashed with bcrypt and a salt.
- Data page: view, search and sort the marks.
- Dashboard page: headline numbers and charts, with filters.
- Manage page: add, edit and delete rows.
- Ask AI page: ask questions about the data (needs an API key).
- Protected pages: logged-out users are stopped and asked to log in.

## Install

1. Install Python 3.10 or newer.
2. Open a terminal in the project folder.
3. Install the packages:

       pip install -r requirements.txt

## Run

1. Create the sample data (only needed if DATA/raw.csv is missing):

       python fetch_data.py

2. Load the data into the database:

       python load_data.py

3. Start the app:

       python -m streamlit run Welcome.py

4. In the browser, open the Student Registration tab, make an account, then log in.

## Ask AI page 

This page needs a free API key from console.groq.com.

1. Make a folder called .streamlit in the project folder.
2. Inside it, make a file called secrets.toml and write: AI_API_KEY = "your key"
3. Restart the app.

The secrets file is listed in .gitignore, so it is never uploaded to GitHub.

## Project structure

- Welcome.py: the main page with login and registration
- pages/: Data, Dashboard, Manage and Ask AI pages
- app_model/: db.py (connection), schema.py (users table), users.py (register and login), session.py (login state), records.py (create, read, update, delete), ai.py (AI request)
- DATA/: raw.csv and the students.db database
- fetch_data.py: creates the sample data
- load_data.py: loads the CSV into the database
- tests/: automated tests

## Tests

Run all the tests with:

    python -m pytest

There are 10 tests. They cover password hashing and salting, checking passwords, registering and logging in, and adding, updating and deleting records.

