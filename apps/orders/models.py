from django.db import models
from django.contrib.auth.models import User
from apps.products.models import Product
from .services import OrderCalculationService
from apps.products.services import StockService

class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        PAID = 'paid', 'Paid'
        SHIPPED = 'shipped', 'Shipped'
        CANCELED = 'canscled', 'Canceled'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', null = True, blank = True)
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default = Status.PENDING
    )

    @property
    def total(self):
        return OrderCalculationService.calculate_order_cost(self.items.all())

    def __str__(self):
        return f"Order {self.id} by {self.name}"
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
    @property
    def cost(self):
        return OrderCalculationService.calculate_item_cost(self.price, self.quantity)
    
    def save(self, *args, **kwargs):
        if (self.price is None or self.price == 0) and self.product:
            self.price = self.product.price
        if not self.pk:
            StockService.reduce_stock(self.product, self.quantity)
        else:
            old_item = OrderItem.objects.get(pk = self.pk)
            diff = self.quantity - old_item.quantity
            if diff > 0:
                StockService.reduce_stock(self.product, diff)
            if diff < 0:
                StockService.restore_stock(self.product, abs(diff))
        super().save(*args, **kwargs)

    
    def delete(self, *args, **kwargs):
        if self.product:
            StockService.restore_stock(self.product, self.quantity)
        super().delete(*args, **kwargs)