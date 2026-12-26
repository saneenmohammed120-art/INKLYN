# INKLYN — Django Blog Management System

## Setup in VS Code (Windows)

1. Extract this folder and open it in VS Code.
2. Open Terminal → New Terminal.
3. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env` and enter your PostgreSQL password.
6. Create a PostgreSQL database named `inklyn_db` in pgAdmin or psql.
7. Run:

   ```powershell
   python manage.py makemigrations articles
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

8. Open http://127.0.0.1:8000/

Admin panel: http://127.0.0.1:8000/django-admin/

## Important

- Do not share your `.env` file or commit it to Git.
- The admin approval workflow and additional management screens will be completed in the next development steps.
- Like, comment, and view-count foundations are included. Views are counted once per browser session per blog.
