# DealAyo_Django

DealAyo e-commerce website clone built with Django and Django REST Framework - products, categories, cart, wishlist, compare, search and REST APIs (Django internship project).

## Features
- Homepage with product listing, photos and prices in NPR
- Category pages and product detail pages
- Search products by name
- User registration, login and logout
- Cart - add, view, remove items with total (REST API)
- Wishlist - add, view and remove items
- Compare up to 3 products side by side
- Product reviews with rating - post and delete own review
- Order checkout - place order from cart (order placement only, no payment gateway)
- Admin panel to manage products, categories, cart, wishlist, reviews and orders

## Tech Stack
- Python 3.13, Django 6.1
- Django REST Framework 3.18
- HTML, Tailwind CSS, JavaScript (fetch API)
- SQLite database
- Postman for API testing

## API Endpoints
- GET /api/products/ - list products
- GET /api/products/<id>/ - product detail
- GET /api/categories/ - list categories
- POST /api/products/create/ - create product (login required)
- GET /api/cart/ - view cart (login required)
- POST /api/cart/add/ - add to cart
- DELETE /api/cart/remove/<id>/ - remove cart item
- GET /api/wishlist/ - view wishlist (login required)
- POST /api/wishlist/add/ - add to wishlist
- DELETE /api/wishlist/remove/<id>/ - remove wishlist item
- POST /api/orders/checkout/ - place order from cart
- GET /api/orders/ - view my orders

## How to Run
1. Clone this repository
2. Create a virtual environment: python -m venv venv
3. Activate it: venv\Scripts\activate
4. Install requirements: pip install -r requirements.txt
5. Run migrations: python manage.py migrate
6. Create admin user: python manage.py createsuperuser
7. Start the server: python manage.py runserver
8. Open http://127.0.0.1:8000/ in a browser

## Author
Suyesh Bhattarai - Django Internship Project