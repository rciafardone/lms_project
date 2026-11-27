# LMS Project

Full-stack Learning Management System (LMS) started on **15/10/2026**.

- **Backend:** Python, Django, Django REST Framework (DRF), and SQLite to manage data and process HTTP requests.
- **Frontend:** React user interface to interact with the backend API.
- **Repository:** [https://github.com/rciafardone/lms_project](https://github.com/rciafardone/lms_project)

## Project Structure

```text
lms_project/
├── backend/       # Active focus (manage.py, project config)
├── frontend/      # React application (planned)
└── venv/          # Python virtual environment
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
