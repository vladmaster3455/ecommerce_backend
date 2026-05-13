from rest_framework import serializers

from .models import Order, OrderItem, Payment
from .services import CheckoutService, PaymentService


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = OrderItem
        fields = ("id", "product", "product_name", "quantity", "unit_price")


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ("id", "status", "provider_reference", "created_at")


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    payment = PaymentSerializer(read_only=True)

    class Meta:
        model = Order
        fields = ("id", "status", "total_amount", "shipping_address", "items", "payment", "created_at")
        read_only_fields = ("status", "total_amount")


class CheckoutSerializer(serializers.Serializer):
    shipping_address = serializers.CharField(min_length=10)

    def save(self, **kwargs):
        return CheckoutService.checkout(self.context["request"].user, self.validated_data["shipping_address"])


class PayOrderSerializer(serializers.Serializer):
    def save(self, **kwargs):
        return PaymentService.simulate_payment(self.context["order"])
