[Uploading README.md…]()
# Student Management System (Python CLI)

A simple command-line CRUD app built with pure Python and JSON persistence.

## Features
- Add a student (with duplicate roll number check)
- View all students
- Search a student by roll number
- Update student details (prevents duplicate roll numbers)
- Delete a student
- Saves records automatically to `student.json`

## How to Run
```bash
python main.py
```

## What I Learned
- File handling with `with open(...)` and `json.load()` / `json.dump()`
- Handling errors with `try / except` (`FileNotFoundError`, `ValueError`)
- Structuring scripts with `if __name__ == "__main__":`
