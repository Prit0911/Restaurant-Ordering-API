from rest_framework import serializers

from menu.models import MenuItem
from .models import Cart, CartItem


class CartItemSerializer(serializers.ModelSerializer):
    menu_item_name = serializers.CharField(
        source="menu_item.name",
        read_only=True,
    )

    menu_item_price = serializers.DecimalField(
        source="menu_item.price",
        max_digits=10,
        decimal_places=2,
        read_only=True,
    )

    restaurant_name = serializers.CharField(
        source="menu_item.restaurant.name",
        read_only=True,
    )

    class Meta:
        model = CartItem

        fields = (
            "id",
            "menu_item",
            "menu_item_name",
            "restaurant_name",
            "menu_item_price",
            "quantity",
            "special_instruction",
        )


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(
        many=True,
        read_only=True,
    )

    total_items = serializers.SerializerMethodField()
    total_amount = serializers.SerializerMethodField()

    class Meta:
        model = Cart

        fields = (
            "id",
            "customer",
            "items",
            "total_items",
            "total_amount",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "customer",
            "created_at",
            "updated_at",
        )

    def get_total_items(self, obj):
        return sum(item.quantity for item in obj.items.all())

    def get_total_amount(self, obj):
        return sum(
            item.quantity * item.menu_item.price
            for item in obj.items.all()
        )


class AddToCartSerializer(serializers.Serializer):
    """
    Request serializer for adding an item to cart.
    """

    menu_item = serializers.PrimaryKeyRelatedField(
        queryset=MenuItem.objects.filter(
            is_available=True
        )
    )

    quantity = serializers.IntegerField(
        min_value=1,
        default=1,
    )

    special_instruction = serializers.CharField(
        required=False,
        allow_blank=True,
    )


class UpdateCartItemSerializer(serializers.Serializer):
    """
    Request serializer for updating quantity.
    """

    quantity = serializers.IntegerField(
        min_value=1,
    )