# Using the get_context_data() Method
#
# Create a CustomDetailView class based on DetailView that displays a model object and adds the key 'custom_message' with the value "Hello from CustomDetailView" to the context. The value must be available in your template.
#
# Requirements:
#
# 1. The CustomDetailView class must inherit from the built-in DetailView class.
# 2. The program must define a class named CustomDetailView.
# 3. The get_context_data() method must be overridden in the CustomDetailView class.
# 4. The get_context_data() method must add the key 'custom_message' with the value "Hello from CustomDetailView" to the context.
# 5. The value of the 'custom_message' key must be available in the template connected to CustomDetailView.
# 6. CustomDetailView must provide the display of model object data in the template, as intended by the standard DetailView.
#
# 🇺🇦 Ukrainian version:
#
# Використання методу get_context_data()
#
# Створи клас CustomDetailView на основі DetailView, який виводить об'єкт моделі та додає в контекст ключ 'custom_message' зі значенням "Hello from CustomDetailView". Значення повинно бути доступне у твоєму шаблоні.
#
# Вимоги:
#
# 1. Клас CustomDetailView має бути наслідуваний від вбудованого класу DetailView.
# 2. Програма має визначити клас з ім'ям CustomDetailView.
# 3. У класі CustomDetailView має бути перевизначений метод get_context_data().
# 4. Метод get_context_data() має додати в контекст ключ 'custom_message' зі значенням "Hello from CustomDetailView".
# 5. Значення ключа 'custom_message' повинно бути доступним у шаблоні, який пов'язаний з CustomDetailView.
# 6. CustomDetailView має забезпечувати відображення даних об'єкта моделі у шаблоні, як це передбачено у стандартному DetailView.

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
