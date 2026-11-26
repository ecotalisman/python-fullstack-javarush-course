# Displaying a List of Objects
#
# Create a class-based view to display a list of model objects using ListView.
#
# The model can be named `Article` with the fields `title` and `content`.
#
# Configure the `articles_list.html` template so that it displays all article titles.
#
# Do not forget to add a route for this view in urls.py.
#
# Requirements:
#
# 1. The view must be implemented using the ListView class.
# 2. An Article model with the fields title and content must be created.
# 3. In the class-based view, the Article model must be specified through the model attribute.
# 4. The `articles_list.html` template must be used to display the data.
# 5. The `articles_list.html` template must display the article titles, the title fields, from the Article model.
# 6. In urls.py, a route must be configured that connects a URL with the created view.
#
# 🇺🇦 Ukrainian version:
#
# Відображення списку об'єктів
#
# Створи класове представлення для відображення списку об'єктів моделі, використовуючи ListView.
#
# Модель можна назвати `Article` з полями `title` (заголовок) і `content` (зміст).
#
# Налаштуй шаблон `articles_list.html`, щоб він виводив усі заголовки статей.
#
# Не забудь додати маршрут для цього представлення в urls.py.
#
# Вимоги:
#
# 1. Представлення повинно бути реалізоване за допомогою класу ListView.
# 2. Необхідно створити модель Article з полями title (заголовок) і content (зміст).
# 3. У класовому представленні має бути вказана модель Article через атрибут model.
# 4. Шаблон `articles_list.html` повинен використовуватись для відображення даних.
# 5. Шаблон `articles_list.html` має виводити заголовки статей, поля title, з моделі Article.
# 6. У urls.py треба налаштувати маршрут, який буде зв'язувати URL з створеним представленням.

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
