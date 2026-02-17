from django.urls import path
from .views import AddToCartView, CartView, UpdateCartItemView, RemoveCartItemView, CheckoutView

urlpatterns = [
    path('cart/',CartView.as_view(), name='cart'),
    path('cart/add/', AddToCartView.as_view(), name='add-to-cart'),
    path('cart/item/<int:item_id>/update/', UpdateCartItemView.as_view()),
    path('cart/item/<int:item_id>/remove/', RemoveCartItemView.as_view()),
    path('cart/checkout/', CheckoutView.as_view(), name = 'checkout')
]