# створення віртуального середовища
python -m venv .venv

# запуск віртуального середовища
.venv/Scripts/activate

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



# Запуск після clone
python -m venv .venv

.venv/Scripts/activate

pip install -r .\requirements.txt

python manage.py migrate

python manage.py runserver

python manage.py tailwind install

python manage.py tailwind start

# встановлення django-tailwind
python -m pip install 'django-tailwind[cookiecutter,honcho,reload]'

# init tailwind
python .\manage.py tailwind init

# встановлення tailwind
python manage.py tailwind install

# запуск tailwind
python manage.py tailwind start