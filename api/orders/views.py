from django.shortcuts import render
from rest_framework import generics
from apps.orders.models import Order
from .serializers import OrderSerializer
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

class OrderListCreateAPIViev(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Order.objects.all()
        return Order.objects.filter(user = self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)