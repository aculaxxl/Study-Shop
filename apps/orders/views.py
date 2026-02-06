from django.shortcuts import render
from rest_framework import generics
from apps.orders.models import Order
from apps.orders.serializers import OrderSerializer

class OrderListCreateAPIViev(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer