from rest_framework import serializers
from apps.products.models import Product
from apps.cart.models import Cart, CartItem

class CartItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source = 'product.name')
    product_price = serializers.ReadOnlyField(source = 'product.price')
    product_stock = serializers.ReadOnlyField(source = 'product.stock')

    product = serializers.PrimaryKeyRelatedField(
        queryset = Product.objects.all()
    )
    class Meta:
        model = CartItem
        fields = ['id', 'product', 'quantity', 'product_name', 'product_price', 'product_stock']

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than zero")
        product_id = self.initial_data.get('product')
        if product_id:
            try:
                product = Product.objects.get(id = product_id)

                if value > product.stock:
                    raise serializers.ValidationError(
                        f"There are only {product.stock} items in stock"
                    )
            except Product.DoesNotExist:
                return serializers.ValidationError("Product not found")
        return value
        
    
class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many = True, read_only = True)
    total = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id', 'items', 'total']

    def get_total(self, obj):
        return obj.total
    
class CartItemUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['quantity'] 