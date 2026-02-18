from django.shortcuts import render
from rest_framework import generics, permissions, viewsets
from apps.products.models import Product
from .serializers import ProductSerializer
from drf_yasg.utils import swagger_auto_schema

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]
    