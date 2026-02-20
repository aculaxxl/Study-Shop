from rest_framework.exceptions import ValidationError
from .models import Product

class StockService:

    @staticmethod
    def check_aviability(product, quantity):
        product.refresh_from_db()

        if product.stock < quantity:
            raise ValidationError(f'Not enought product {product.name}, aviable: {product.stock}')
        return True
    
    @staticmethod
    def reduce_stock(product, quantity):
        StockService.check_aviability(product, quantity)
        product.stock -= quantity
        product.save()

    @staticmethod
    def restore_stock(product, quantity):
        product.stock += quantity
        product.save()

    @staticmethod
    def order_counter(product):
        product.order_count += 1
        product.save(update_fields = ['order_count'])
        return True
    
    @staticmethod
    def order_counter_minus(product):
        product.order_count -= 1
        product.save(update_fields = ['order_count'])
        return True