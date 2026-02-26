from django.urls import path
from .views import AddToCartView, CartView, UpdateCartItemView, RemoveCartItemView, CheckoutView, OrderDetailSecretView


urlpatterns = [
    path('',CartView.as_view(), name='cart'),
    path('add/', AddToCartView.as_view(), name='add-to-cart'),
    path('item/<int:item_id>/update/', UpdateCartItemView.as_view()),
    path('item/<int:item_id>/remove/', RemoveCartItemView.as_view()),
    path('checkout/', CheckoutView.as_view(), name = 'checkout'),
    path('api/orders/secret/<uuid:secret_key>/', 
         OrderDetailSecretView.as_view(), 
         name='order-detail-secret'),
]