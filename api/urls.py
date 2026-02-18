from django.urls import path, include

urlpatterns = [
    path("products/", include("api.products.urls")),
    path("orders/", include("api.orders.urls")),
    path("users/", include("api.users.urls")),
    path("profiles/", include("api.profiles.urls")),
    path("cart/", include("api.cart.urls"))
]