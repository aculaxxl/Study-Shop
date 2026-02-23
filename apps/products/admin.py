from django.contrib import admin
from .models import Product, Category, Review

class ReviewInLine(admin.TabularInline):
    model = Review
    extra = 1
    fields = ['user', 'rating','text', 'created_at' ]
    readonly_fields = ['created_at']
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ['name', 'slug']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'order_count', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'description']
    inlines = [ReviewInLine]

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']