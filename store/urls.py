from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('category/<slug:slug>/', views.category_products, name='category_products'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/api/products/', views.cart_api_products, name='cart_api_products'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('checkout/submit/', views.checkout_submit, name='checkout_submit'),
]
