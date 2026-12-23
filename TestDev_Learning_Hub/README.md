# TestDev Academy

A beginner-friendly learning library for software testing and software development. The first version includes searchable and filterable topic cards, short original learning guides, practical exercises, and links to official documentation.

Topics include testing fundamentals and design, bug reporting, Python, web development, automation, Robot Framework, Selenium, Playwright, API testing, Git, CI/CD, and SQL.

## Run locally on Windows

From this directory, install Flask and start the development server:

```powershell
..\.venv\Scripts\python.exe -m pip install -r requirements.txt
..\.venv\Scripts\python.exe app.py
```

Open `http://127.0.0.1:5000` in your browser. The virtual environment command above uses the `.venv` folder in the parent directory; use your Python installation if you do not have that environment.

## Run the tests

```powershell
..\.venv\Scripts\python.exe -m unittest discover -s tests
```
