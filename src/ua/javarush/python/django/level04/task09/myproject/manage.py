# Creating a Simple ListView
#
# Create a class-based ListView for the Product model, which contains the fields name, product name, and price, product price.
#
# Create the corresponding template to display the list of all products, where each product is displayed in the format: "Product name - Price".
#
# Name the view ProductListView, and the template product_list.html.
#
# Set the context object name for the product list as "products".
#
# Requirements:
#
# 1. A class-based ListView must be created to work with the Product model.
# 2. The created view must be named ProductListView.
# 3. ProductListView must be connected to the Product model.
# 4. The template connected to ProductListView must be named product_list.html.
# 5. In the template, products must be displayed in the format: "Product name - Price".
# 6. In ProductListView, the context object name must be set to "products".
# 7. The correct connection between ListView and the product_list.html template must be provided to display the data.
# 8. The view must pass to the template a list of all products contained in the Product model.
#
# 🇺🇦 Ukrainian version:
#
# Створення простого ListView
#
# Створи представлення на основі класу ListView для моделі Product, яка містить поля name (назва продукту) та price (ціна продукту).
#
# Створи відповідний шаблон для відображення списку всіх продуктів, де кожен продукт виводиться у форматі: "Назва продукту - Ціна".
#
# Назви представлення ProductListView, шаблон - product_list.html.
#
# Вкажи ім'я контекстного об'єкта для списку продуктів як "products".
#
# Вимоги:
#
# 1. Потрібно створити представлення на основі класу ListView для роботи з моделлю Product.
# 2. Назвати створене представлення ProductListView.
# 3. Представлення ProductListView повинно бути пов'язане з моделлю Product.
# 4. Шаблон, пов'язаний з ProductListView, повинен називатись product_list.html.
# 5. У шаблоні продукти мають відображатися у форматі: "Назва продукту - Ціна".
# 6. У представленні ProductListView потрібно вказати ім'я контекстного об'єкта як "products".
# 7. Необхідно забезпечити правильний зв'язок між ListView і шаблоном product_list.html для відображення даних.
# 8. Представлення повинно передавати у шаблон список усіх продуктів, що містяться у моделі Product.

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
