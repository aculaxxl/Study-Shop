from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from apps.cart.models import Cart, CartItem
from .serializers import CartItemSerializer, CartSerializer, CartItemUpdateSerializer
from apps.orders.models import Order, OrderItem
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from apps.products.models import Product
from apps.orders.models import Order
from django.urls import reverse
from .tasks import send_order_notification


class AddToCartView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(request_body=CartItemSerializer)
    def post(self, request):
        serializer = CartItemSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)

        product = serializer.validated_data['product']
        quantity = serializer.validated_data['quantity']

        cart, created = Cart.objects.get_or_create(user = request.user)

        cart_item, item_created = CartItem.objects.get_or_create(
            cart = cart,
            product = product,
            defaults={'quantity': quantity}
        )

        if not item_created:
            cart_item.quantity += quantity
            cart_item.save()

        return Response(CartItemSerializer(cart_item).data, status = status.HTTP_200_OK)
    
class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart, created = Cart.objects.get_or_create(user = request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)

class UpdateCartItemView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(request_body=CartItemUpdateSerializer)
    def patch(self, request, item_id):
        try:
            cart_item = CartItem.objects.get(
                product_id = item_id,
                cart__user = request.user
            
            )
        except CartItem.DoesNotExist:
            return Response(
                {'detail': 'Item not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        quantity = request.data.get('quantity')

        try:
            quantity = int(quantity)
        except(ValueError, TypeError):
            return Response(
                {'detail':'Quantity must be a valid value'}, status=status.HTTP_400_BAD_REQUEST
            )
        if quantity <= 0:
            return Response(
                {'detail': 'Quantity must be greater than zero'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if quantity > int(cart_item.product.stock):
            return Response(
                {'detail': f'Not enought goods. There are only {cart_item.product.stock} items in stock'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cart_item.quantity = quantity
        cart_item.save()

        return Response({'detail': 'Quantity is updated'}, status=status.HTTP_200_OK)
    
class RemoveCartItemView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, item_id):
        try:
            cart_item = CartItem.objects.get(
                product_id = item_id,
                cart__user = request.user
            )
        except CartItem.DoesNotExist:
            return Response(
                {'detail': 'Item not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        cart_item.delete()
        return Response({'detail': 'Item removed'})

class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        try:
            cart = request.user.cart
        except:
            return Response(
                {'detail': 'Cart is empty'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not cart.items.exists():
            return Response(
                {'detail': 'Cart is empty'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order = Order.objects.create(
            user = request.user,
            name = f"Order by {request.user.username}"
        )

        items = cart.items.select_related('product').all()
        for item in items:
            
            if item.product.stock < item.quantity:
                return Response(
                    {'detail': f"Not enought goods. There are only {item.product.stock} items in stock"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        for item in items:
            product = item.product
            
            OrderItem.objects.create(
                order = order,
                product = item.product,
                quantity = item.quantity,
                price = item.product.price
            )
        cart.items.all().delete()
        
        relative_url = reverse('order-detail-secret',kwargs={'secret_key':order.secret_key})
        full_url = request.build_absolute_uri(relative_url)
        send_order_notification(order.id, full_url)

        return Response({'detail': 'Order created successfully'})
    
class OrderDetailSecretView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, secret_key):
        order = get_object_or_404(Order, secret_key = secret_key)

        items_data = []
        for item in order.items.all():  
            items_data.append({
                "product": item.product.name,
                "quantity": item.quantity,
                "total item price": str(item.price*item.quantity)
            })


        data = {
            "order_id": order.id,
            "customer_username": order.user.username,
            "customer_email": order.user.email,
            "items": items_data
        }

        return Response(data)