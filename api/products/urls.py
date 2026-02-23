from django.urls import path, include
from .views import ProductViewSet, ReviewViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r"reviews", ReviewViewSet, basename='review')
router.register(r"", ProductViewSet, basename='product')


urlpatterns = [
    path("", include(router.urls)),
]