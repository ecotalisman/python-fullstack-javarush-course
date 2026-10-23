# Creating a DetailView to Display Product Details
#
# Create a class-based DetailView for the Product model.
#
# The view must display information about a specific product, including its name and price.
#
# Name the view ProductDetailView, and the template product_detail.html.
#
# Set the context object name as "product".
#
# Configure the URL in urls.py to use DetailView at the route 'products/<int:pk>/'.
#
# Requirements:
#
# 1. The view must be implemented based on Django's built-in DetailView class.
# 2. The view class must be named ProductDetailView.
# 3. DetailView must be configured to work with the Product model.
# 4. The context object in the passed data must be available in the template under the name "product".
# 5. The view must use the specified product_detail.html template file to display the information.
# 6. In the urls.py file, a route of the form 'products/<int:pk>/' must be configured to call this view.
# 7. The product name and price must be displayed in the template.
# 8. DetailView must correctly handle dynamic parameters, for example, pk, from the URL.
#
# 🇺🇦 Ukrainian version:
#
# Створення DetailView для відображення деталей продукту
#
# Створи представлення на базі класу DetailView для моделі Product.
#
# Представлення має показувати інформацію про конкретний продукт, включно з його назвою та ціною.
#
# Назви представлення ProductDetailView, шаблон - product_detail.html.
#
# Вкажи ім'я контекстного об'єкта як "product".
#
# Налаштуй URL-адресу в urls.py для використання DetailView за маршрутом 'products/<int:pk>/'.
#
# Вимоги:
#
# 1. Представлення має бути реалізоване на основі вбудованого класу Django - DetailView.
# 2. Клас представлення повинен називатися ProductDetailView.
# 3. DetailView має бути налаштований для роботи з моделлю Product.
# 4. Контекстний об'єкт у переданих даних має бути доступний в шаблоні під іменем "product".
# 5. Представлення має використовувати вказаний файл шаблону product_detail.html для показу інформації.
# 6. У файлі urls.py має бути налаштований маршрут вигляду 'products/<int:pk>/' для виклику цього представлення.
# 7. У шаблоні мають відображатися назва і ціна продукту.
# 8. DetailView повинен коректно обробляти динамічні параметри, наприклад, pk, з URL.

"""
Main file for managing the Django project.
It is run with commands such as "python manage.py runserver".
"""

import os
import sys


def main():
    try:
        # Set the environment variable for Django settings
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
