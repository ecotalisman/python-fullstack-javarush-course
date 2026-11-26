# Creating and Updating an Object
#
# Implement a view for creating a new article using CreateView. The form must accept the article title and text.
#
# Implement a view for updating an existing article using UpdateView. Configure the corresponding routes in urls.py.
#
# After creating or updating an article, the user must be redirected to the page with the list of all articles.
#
# Requirements:
#
# 1. A CreateView-based view must be implemented to create a new article.
# 2. An UpdateView-based view must be implemented to update an existing article.
# 3. The form must contain fields for entering the article title and text.
# 4. In the urls.py file, routes for CreateView and UpdateView must be configured.
# 5. After successfully creating or updating an article, the user must be redirected to the page with the article list.
# 6. The appropriate model must be used to work with article data, for example, the Article model.
# 7. Templates must be created to display the article creation and update forms.
# 8. Data must be saved or updated in the database when using CreateView and UpdateView.
# 9. UpdateView must correctly load the data of an existing article for editing.
#
# 🇺🇦 Ukrainian version:
#
# Створення та оновлення об'єкта
#
# Реалізуй view для створення нової статті за допомогою CreateView. Форма повинна приймати заголовок і текст статті.
#
# Реалізуй view для оновлення існуючої статті за допомогою UpdateView. Налаштуй відповідні маршрути в urls.py.
#
# Після створення або оновлення статті користувач має бути перенаправлений на сторінку зі списком усіх статей.
#
# Вимоги:
#
# 1. Потрібно реалізувати view на основі CreateView для створення нової статті.
# 2. Потрібно реалізувати view на основі UpdateView для оновлення існуючої статті.
# 3. Форма повинна містити поля для введення заголовку та тексту статті.
# 4. У файлі urls.py потрібно налаштувати маршрути для CreateView та UpdateView.
# 5. Після успішного створення або оновлення статті користувач має бути перенаправлений на сторінку зі списком статей.
# 6. Слід використовувати відповідну модель для роботи з даними статті, наприклад, модель Article.
# 7. Потрібно створити шаблони для відображення форми створення й оновлення статті.
# 8. Дані мають зберігатися або оновлюватися в базі даних при використанні CreateView та UpdateView.
# 9. UpdateView повинен коректно завантажувати дані існуючої статті для їх редагування.

"""
Main file for managing the Django project.
It is run with commands such as "python manage.py runserver".
"""

import os
import sys


def main():
    try:
        # Set the environment variable to use the Django settings
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")

        # Import the utility for executing project management commands
        from django.core.management import execute_from_command_line

        # Execute the command passed in the command-line arguments
        execute_from_command_line(sys.argv)
    except ImportError as exc:
        # Display an error message if Django is not installed
        print("Error: Django is not installed or not found!")
        print("Run 'pip install django' or 'pip install -r requirements.txt'.")

        sys.exit(1)  # Exit with an error code


if __name__ == "__main__":
    main()
