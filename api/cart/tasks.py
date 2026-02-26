from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from apps.orders.models import Order

@shared_task
def send_order_notification(order_id, full_url):
    try:
        order = Order.objects.get(id = order_id)
        subject = f"New order №{order.id} - {order.user.username}"
        message = (
            f"You have new order №{order.id}.\n\n"
            f"Details:\n{full_url}"
        )
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [settings.ADMIN_EMAIL],
            fail_silently=False,
        )
    except Order.DoesNotExist:
        pass 