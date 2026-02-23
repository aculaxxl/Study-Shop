from django.shortcuts import render
from django.db.models import Sum, F
from rest_framework import generics
from apps.orders.models import Order
from .serializers import OrderSerializer
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from django_filters import rest_framework as filters


class OrderFilter(filters.FilterSet):
    status = filters.ChoiceFilter(choices = Order.Status.choices)

    created_at_after = filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at_before = filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')

    total_after = filters.NumberFilter(field_name='total_price', lookup_expr='gte')
    total_before = filters.NumberFilter(field_name='total_price', lookup_expr='lte')

    class Meta:
        model = Order
        fields = ['status']

class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter] 
    ordering_fields = ['created_at', 'total_price']
    ordering = ['-created_at']
    filterset_class = OrderFilter


    def get_queryset(self):

        if getattr(self, 'swagger_fake_view', False):
            return Order.objects.none()
        
        if self.request.user.is_anonymous:
            return Order.objects.none()
        
        if self.request.user.is_staff:
            queryset = Order.objects.all()
        else:
            queryset = Order.objects.filter(user = self.request.user)

        queryset = queryset.annotate(
            total_price = Sum(F('items__price') * F('items__quantity'))
        )
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

