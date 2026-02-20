from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    """stock of goods in a warehouse"""
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    order_count = models.PositiveIntegerField(default=0, editable=False)
    

    def __str__(self):
        return f"{self.name} (Remaining goods: {self.stock})"