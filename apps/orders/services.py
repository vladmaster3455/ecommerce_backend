import uuid

from django.db import transaction
from rest_framework.exceptions import ValidationError

from apps.cart.services import CartService

from .models import Order, OrderItem, Payment


class CheckoutService:
    @staticmethod
    @transaction.atomic
    def checkout(user, shipping_address):
        cart = CartService.get_cart(user)
        items = list(cart.items.select_related("product").select_for_update())
        if not items:
            raise ValidationError("Le panier est vide.")
        total = 0
        for item in items:
            if item.product.stock < item.quantity:
                raise ValidationError(f"Stock insuffisant pour {item.product.name}.")
            total += item.subtotal
        order = Order.objects.create(user=user, shipping_address=shipping_address, total_amount=total)
        for item in items:
            product = item.product
            product.stock -= item.quantity
            product.save(update_fields=["stock", "updated_at"])
            OrderItem.objects.create(order=order, product=product, quantity=item.quantity, unit_price=product.price)
        cart.items.all().delete()
        return order


class PaymentService:
    @staticmethod
    @transaction.atomic
    def simulate_payment(order):
        if order.status != Order.Status.PENDING:
            raise ValidationError("Cette commande ne peut plus etre payee.")
        payment, _ = Payment.objects.get_or_create(order=order)
        payment.status = Payment.Status.SUCCESS
        payment.provider_reference = f"SIM-{uuid.uuid4().hex[:12].upper()}"
        payment.save(update_fields=["status", "provider_reference", "updated_at"])
        order.status = Order.Status.PAID
        order.save(update_fields=["status", "updated_at"])
        return payment
