from django.urls import path
from django.contrib.auth import views as auth_views
from . import views, api_views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('cart/', views.cart, name='cart'),
    path('api/products/', api_views.product_list, name='api_product_list'),
    path('api/categories/', api_views.category_list, name='api_category_list'),
    path('api/products/<int:id>/', api_views.product_detail_api, name='api_product_detail'),
    path('api/cart/', api_views.cart_list, name='api_cart_list'),
    path('api/cart/add/', api_views.cart_add, name='api_cart_add'),
    path('api/cart/remove/<int:id>/', api_views.cart_remove, name='api_cart_remove'),
    path('api/products/create/', api_views.product_create, name='api_product_create'),
    path('category/<int:id>/', views.category_products, name='category_products'),
    path('api/wishlist/', api_views.wishlist_list, name='api_wishlist_list'),
    path('api/wishlist/add/', api_views.wishlist_add, name='api_wishlist_add'),
    path('api/wishlist/remove/<int:id>/', api_views.wishlist_remove, name='api_wishlist_remove'),
    path('wishlist/', views.wishlist_page, name='wishlist_page'),
    path('compare/', views.compare_page, name='compare_page'),
    path('compare/add/<int:id>/', views.compare_add, name='compare_add'),
    path('compare/remove/<int:id>/', views.compare_remove, name='compare_remove'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('review/delete/<int:id>/', views.review_delete, name='review_delete'),
    path('api/orders/', api_views.order_list, name='api_order_list'),
    path('api/orders/checkout/', api_views.checkout, name='api_checkout'),
]
