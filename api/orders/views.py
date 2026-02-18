from django.shortcuts import render
from rest_framework import generics
from apps.orders.models import Order
from .serializers import OrderSerializer
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated


class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    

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