# встановлення django
python -m pip install django

# перевірка версії
python -m django --version

# створення проекту
django-admin startproject project_name .

# початкові міграції
python manage.py migrate

# запуск серверу
python manage.py runserver

# створення застосунку
python manage.py startapp app_name

# створення міграцій
python manage.py makemigrations

# створення аккаунта адміну
python manage.py createsuperuser