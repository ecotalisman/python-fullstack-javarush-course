# Passing Context to TemplateView
#
# Create a subclass of TemplateView that will pass the company name and its description to the template.
#
# Add the following data in the `get_context_data` method: `company_name = "Tech Co."` and `company_description = "Leading innovator in tech solutions."`.
#
# Configure routing for the `/about/` URL and connect your `about.html` template to the class.
#
# In the template, display the passed data inside the `<h1>` and `<p>` tags.
#
# Requirements:
#
# 1. A subclass of TemplateView must be created to handle the request.
# 2. In the TemplateView subclass, the `get_context_data` method must be overridden and the data `company_name = "Tech Co."` and `company_description = "Leading innovator in tech solutions."` must be added to the context.
# 3. The TemplateView subclass must use the `about.html` template to display the content.
# 4. The application must contain a `/about/` URL route connected to the created TemplateView subclass.
# 5. In the `about.html` file, the passed data must be displayed: the `company_name` value inside the `<h1>` tag, and the `company_description` value inside the `<p>` tag.
#
# 🇺🇦 Ukrainian version:
#
# Передача контексту в TemplateView
#
# Створи клас-нащадок TemplateView, який буде передавати в шаблон ім'я компанії та її опис.
#
# Додай в метод `get_context_data` дані: `company_name = "Tech Co."` і `company_description = "Leading innovator in tech solutions."`.
#
# Налаштуй маршрутизацію для URL `/about/` і підключи до класу твій шаблон `about.html`.
#
# У шаблоні виведи передані дані всередині тегів `<h1>` і `<p>`.
#
# Вимоги:
#
# 1. Потрібно створити клас-нащадок від TemplateView для обробки запиту.
# 2. У класі-нащадку TemplateView потрібно перевизначити метод `get_context_data` і додати в контекст дані `company_name = "Tech Co."` і `company_description = "Leading innovator in tech solutions."`.
# 3. Клас-нащадок TemplateView має використовувати шаблон `about.html` для відображення контенту.
# 4. Додаток має містити URL-маршрут `/about/`, пов’язаний зі створеним класом-нащадком TemplateView.
# 5. У файлі `about.html` потрібно вивести передані дані: значення `company_name` всередині тегу `<h1>`, а значення `company_description` всередині тегу `<p>`.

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
