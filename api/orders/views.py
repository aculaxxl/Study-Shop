from django.shortcuts import render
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
    class Meta:
        model = Order
        fields = ['status']
class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter] 
    ordering_fields = ['created_at']
    ordering = ['-created_at']
    filterset_class = OrderFilter


    def get_queryset(self):

        if getattr(self, 'swagger_fake_view', False):
            return Order.objects.none()
        
        if self.request.user.is_anonymous:
            return Order.objects.none()
        
        if self.request.user.is_staff:
            return Order.objects.all()
        return Order.objects.filter(user = self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

