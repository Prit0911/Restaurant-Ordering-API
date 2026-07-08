from rest_framework import serializers

from .models import (
    Order,
    OrderItem,
)


class OrderItemSerializer(serializers.ModelSerializer):
    """
    Serializer for order items.
    """

    class Meta:
        model = OrderItem

        fields = (
            "id",
            "menu_item_name",
            "menu_item_price",
            "quantity",
            "special_instruction",
            "total_price",
        )

        read_only_fields = fields


class OrderSerializer(serializers.ModelSerializer):
    """
    Serializer for listing and retrieving orders.
    """

    items = OrderItemSerializer(
        many=True,
        read_only=True,
    )

    customer = serializers.StringRelatedField(
        read_only=True,
    )

    restaurant = serializers.StringRelatedField(
        read_only=True,
    )

    delivery_partner = serializers.StringRelatedField(
        read_only=True,
    )

    class Meta:
        model = Order

        fields = (
            "id",
            "customer",
            "restaurant",
            "delivery_partner",
            "status",
            "subtotal",
            "delivery_fee",
            "tax",
            "total",
            "delivery_address",
            "notes",
            "items",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "customer",
            "restaurant",
            "delivery_partner",
            "status",
            "subtotal",
            "delivery_fee",
            "tax",
            "total",
            "created_at",
            "updated_at",
        )


class CreateOrderSerializer(serializers.Serializer):
    """
    Serializer for checkout.
    """

    delivery_address = serializers.CharField()

    notes = serializers.CharField(
        required=False,
        allow_blank=True,
    )


class UpdateOrderStatusSerializer(serializers.Serializer):
    """
    Serializer for updating order status.
    """

    status = serializers.ChoiceField(
        choices=Order.Status.choices,
    )