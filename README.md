# Student Record Manager
A web app to add, view, edit and delete student records, built with Python (Flask), HTML and SQLite.

## How to run
```
pip install -r requirements.txt
python -c "import sqlite3; sqlite3.connect('students.db').executescript(open('schema.sql').read())"
python app.py
```
Then open http://127.0.0.1:5000