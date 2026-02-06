from django.urls import path
from apps.orders.views import OrderListCreateAPIViev

urlpatterns = [
    path("", OrderListCreateAPIViev.as_view(), name="order-list-create")
]