from django.contrib import admin
from django import forms
from django.core.exceptions import ValidationError
from .models import Order, OrderItem

class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        quantity = cleaned_data.get('quantity')
        
        if not self.instance.pk and product and quantity:
            if product.stock < quantity:
                raise ValidationError(
                    f"Not enought {product.name}. Avaible: {product.stock}"
                )
    
        else:
            old_quantity = self.instance.quantity
            diff = quantity - old_quantity
            if diff > 0 and product.stock < diff:
                raise ValidationError(f"Not enought {product.name}. Avaible: {product.stock}")

        return cleaned_data
class OrderItemInLine(admin.TabularInline):
    model = OrderItem
    form = OrderItemForm
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at", "total")
    inlines = [OrderItemInLine]
