from django.urls import path
from .views import OrderListCreateAPIViev

urlpatterns = [
    path("orders/", OrderListCreateAPIViev.as_view(), name="order-list-create")
]