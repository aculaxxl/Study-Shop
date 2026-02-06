from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInLine(admin.TabularInline):
    model = OrderItem
    extra = 1

class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    inlines = [OrderItemInLine]

admin.site.register(Order, OrderAdmin)
