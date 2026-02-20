from rest_framework import  permissions, viewsets
from apps.products.models import Product
from .serializers import ProductSerializer
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    """фільтрування ціни ДО та ВІД, а також чи активний товар"""
    filterset_fields = {
        'price': ['gte', 'lte'],
        'is_active': ['exact']
    }
    """Пошук за назвою та описом товару"""
    search_fields = ['name', 'description']
    """Сортування по ціні"""
    ordering_fields = ['price', 'created_at', 'order_count']
    """Дефолтне сортування по новим товарам"""
    ordering = ['-order_count']
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]
    

    