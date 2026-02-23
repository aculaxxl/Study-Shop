from rest_framework import  permissions, viewsets, filters as drf_filters
from django_filters import rest_framework as filters
from django_filters.rest_framework import DjangoFilterBackend

from apps.products.models import Product, Category
from .serializers import ProductSerializer


class ProductFilter(filters.FilterSet):
    category = filters.CharFilter(field_name='category__slug')
    min_price = filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = filters.NumberFilter(field_name='price', lookup_expr='lte')

    class Meta:
        model = Product
        fields = ['is_active']

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    filter_backends = [DjangoFilterBackend, drf_filters.SearchFilter, drf_filters.OrderingFilter]
    filterset_class = ProductFilter

    """Search: name/description"""
    search_fields = ['name', 'description']
    """Price sort"""
    ordering_fields = ['price', 'created_at', 'order_count']
    """Default sort: added time"""
    ordering = ['-order_count']
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]
    

    

    