from rest_framework import serializers
from apps.products.models import Product, Category, Review
from rest_framework.validators import UniqueTogetherValidator

class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only = True)
    class Meta:
        model = Review
        fields = ['id', 'product', 'user', 'rating', 'text', 'created_at']
 
    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']
class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only = True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset = Category.objects.all(),
        source = 'category',
        write_only = True,
        required = False
    )
    avg_rating = serializers.FloatField(read_only = True)
    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "stock", 'category', 'category_id', "is_active", 'avg_rating']