from rest_framework import serializers
from apps.orders.models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True) 

    class Meta:
        model = Order
        fields = ['id', 'name', 'created_at', 'items']

    def create(self, validated_data):
        items_data = validated_data.pop('items', [])  
        order = Order.objects.create(**validated_data)
        for item in items_data:
            OrderItem.objects.create(order=order, **item)
        return order

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep['items'] = OrderItemSerializer(instance.items.all(), many=True).data
        return rep


    
