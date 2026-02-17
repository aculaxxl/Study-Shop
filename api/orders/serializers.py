from rest_framework import serializers
from apps.products.models import Product
from apps.orders.models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source = 'product.name')
    product_price = serializers.ReadOnlyField(source = 'product.price')
    product = serializers.PrimaryKeyRelatedField(queryset = Product.objects.all())
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity', 'product_name', 'product_price']
    
    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than zero")
        return value


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True) 
    total = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['id', 'user', 'name', 'created_at', 'items', 'total', 'status']
        read_only_fields = ['user', 'total']

    def get_field(self):
        fields = super().get_fields()
        request = self.context.get('request')
        if request and not request.user.is_staff:
            fields['status'].read_only = True
        return fields

    
    def get_total(self, obj):
        return sum([item.product.price*item.quantity for item in obj.items.all()])
    
    def create(self, validated_data):
        items_data = validated_data.pop('items', [])  
        request = self.context.get('request')
        if request is None:
            raise serializers.ValidationError("Request context is required")
        
        order = Order.objects.create(user = request.user, **validated_data)
        for item in items_data:
            OrderItem.objects.create(order=order, **item)
        return order
    

