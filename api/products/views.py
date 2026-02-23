from rest_framework import  permissions, viewsets, filters as drf_filters
from django_filters import rest_framework as filters
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Avg
from rest_framework.exceptions import ValidationError

from apps.products.models import Product, Category, Review
from .serializers import ProductSerializer, ReviewSerializer
from apps.orders.models import OrderItem


class ProductFilter(filters.FilterSet):
    category = filters.CharFilter(field_name='category__slug')
    min_price = filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = filters.NumberFilter(field_name='price', lookup_expr='lte')

    class Meta:
        model = Product
        fields = ['is_active']

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        user = self.request.user
        product = serializer.validated_data['product']
        if Review.objects.filter(product=product, user=user).exists():
            raise ValidationError("You have already reviewed this product.")
        has_ordered = OrderItem.objects.filter(
            order__user = user,
            order__status = 'paid',
            product = product
        ).exists()
        if not has_ordered:
            raise ValidationError("You can only leave a review for the product you ordered")
        serializer.save(user = user)

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.annotate(avg_rating = Avg('reviews__rating')).all()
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
    

    

    