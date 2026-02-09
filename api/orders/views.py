from django.shortcuts import render
from rest_framework import generics
from apps.orders.models import Order
from .serializers import OrderSerializer

class OrderListCreateAPIViev(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer