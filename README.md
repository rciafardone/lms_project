# LMS Project

Full-stack Learning Management System (LMS) started on **15/10/2026**.

- **Backend:** Python, Django, Django REST Framework (DRF), and SQLite to manage data and process HTTP requests.
- **Frontend:** React user interface to interact with the backend API.
- **Repository:** [https://github.com/rciafardone/lms_project](https://github.com/rciafardone/lms_project)

## Project Structure

```text
lms_project/
├── backend/                  # Django project workspace
│   ├── backend/              # Django app (models, views, serializers, admin)
│   ├── lms/                  # Django project configuration (settings, root URLs)
│   ├── venv/                 # Python virtual environment (ignored by Git)
│   ├── db.sqlite3            # SQLite database (ignored by Git)
│   └── manage.py             # Django CLI entry point
├── docs/
│   └── requirements.pdf      # Project specifications and requirements
├── frontend/                 # React application (to be initialized)
└── README.md                 # Project overview and setup guide
```

## Quick Navigation

```bash
cd ~/development/learning_people/projects/lms_project
cd ~/development/learning_people/projects/lms_project/backend
cd ~/development/learning_people/projects/lms_project/frontend
```

## Running the Backend

1. Navigate to the project root:
   ```bash
   cd ~/development/learning_people/projects/lms_project
   ```
2. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```
3. Move into the backend directory containing `manage.py` and start the development server:
   ```bash
   cd ~/development/learning_people/projects/lms_project/backend
   python manage.py runserver
   ```
4. XXX `py` DONT DELETE - COPY and PASTE to add new stuff:
   ```bash
   XXX
   ```

## DB

'''
TABLES:
models.py

We created the tables:

- User
- Course
- Enrollments

Then we make the migration.
From ~/development/learning_people/projects/lms_project/backend
python manage.py makemigrations
python manage.py migrate

SERIALIZERS:
serializers.py
We create the serializers:

- CourseSerializer:
- EnrollmentSerializer:
- UserSerializer:

  '''
