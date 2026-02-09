from rest_framework import serializers
from apps.products.models import Product
from apps.orders.models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity']
    
    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than zero")
        return value

    def validate_product(self, value):
        if not Product.objects.filter(pk = value.pk).exists():
            raise serializers.ValidationError("Product does non exists")
        return value

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True) 

    class Meta:
        model = Order
        fields = ['id', 'name', 'created_at', 'items']
     
    def validate(self, data):
        if not data.get('items'):
            raise serializers.ValidationError({'items':'Order must have at least one item'})
        return data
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
