How to use the Take home exam

1. Clone the Django project from GitHub
Open PyCharm.
Go to File → New Project → Get from Version Control (or VCS → Get from Version Control depending on PyCharm version).
Paste your GitHub repo URL.
Choose a local directory to clone the project.
Click Clone.
Now PyCharm has a copy of your project locally.
________________________________________
2. Create a virtual environment in PyCharm (recommended)
Go to File → Settings → Python Interpreter (Windows) or PyCharm → Preferences → Python Interpreter (Mac).
Click ⚙️ → Add → New environment using Virtualenv.
Choose Python version (usually 3.11 or 3.12 for Django 5.x).
Click OK.
Now your project is using an isolated environment.
________________________________________
3. Install dependencies
If there’s no requirements.txt, you have a couple of options:
Option 1: Check pyproject.toml or Pipfile
Sometimes the project uses Poetry (pyproject.toml) or Pipenv (Pipfile) instead.
If so, use:
# For Pipenv
pip install pipenv
pipenv install

# For Poetry
pip install poetry
poetry install
Option 2: Manually install packages
Open terminal in PyCharm and install Django & other common packages:
pip install django mysqlclient djangorestframework
You can add more if you see ImportError when running the project.
✅ Tip: Once everything works, you can generate requirements.txt:
pip freeze > requirements.txt
________________________________________
4. Create MySQL database
Open MySQL Workbench or use terminal:
CREATE DATABASE your_database_name CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

Or CREATE DATABASE databaseName;
Take note of:
DB Name
Username
Password
Host (usually localhost)
Port (usually 3306)
________________________________________
5. Configure Django to use MySQL
Edit settings.py in your Django project:
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'your_database_name',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
________________________________________
6. Import the SQL file
If you have an SQL dump (e.g., data.sql):
Open MySQL Workbench → your database → File → Run SQL Script → select your file.
Or via terminal:
mysql -u your_username -p your_database_name < path_to_sql_file.sql
________________________________________
7. Run Django
Apply migrations (just in case):
python manage.py makemigrations
python manage.py migrate
Create superuser:
python manage.py createsuperuser
Run the server:
python manage.py runserver
Open browser → http://127.0.0.1:8000/   This is the home page

