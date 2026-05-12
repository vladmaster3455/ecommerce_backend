from django.core.exceptions import ValidationError

from .models import Cart, CartItem


class CartService:
    @staticmethod
    def get_cart(user):
        cart, _ = Cart.objects.get_or_create(user=user)
        return cart

    @classmethod
    def add_item(cls, user, product, quantity):
        if quantity < 1:
            raise ValidationError("La quantite doit etre positive.")
        if product.stock < quantity:
            raise ValidationError("Stock insuffisant.")
        cart = cls.get_cart(user)
        item, created = CartItem.objects.get_or_create(cart=cart, product=product, defaults={"quantity": quantity})
        if not created:
            new_quantity = item.quantity + quantity
            if product.stock < new_quantity:
                raise ValidationError("Stock insuffisant.")
            item.quantity = new_quantity
            item.save(update_fields=["quantity", "updated_at"])
        return item
