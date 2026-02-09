from django.urls import path, include

urlpatterns = [
    path("", include("api.products.urls")),
    path("", include("api.orders.urls")),
]