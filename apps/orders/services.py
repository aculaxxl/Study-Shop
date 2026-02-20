#from .models import Order, OrderItem

class OrderCalculationService:
    @staticmethod
    def calculate_item_cost(price, quantity):
        return price * quantity
    
    @staticmethod
    def calculate_order_cost(order_items):
        total = 0
        for item in order_items:
            item_cost = OrderCalculationService.calculate_item_cost(price = item.price, quantity=item.quantity)
            total += item_cost

        return total
    
