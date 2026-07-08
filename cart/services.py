from django.db import transaction
from rest_framework.exceptions import ValidationError

from .models import Cart, CartItem


class CartService:
    """
    Business logic for cart operations.
    """

    @staticmethod
    @transaction.atomic
    def add_item(
        *,
        user,
        menu_item,
        quantity,
        special_instruction="",
    ):
        """
        Add an item to the customer's cart.
        """

        # Validate stock
        if quantity > menu_item.stock:
            raise ValidationError(
                {
                    "quantity": "Requested quantity exceeds available stock."
                }
            )

        cart, _ = Cart.objects.get_or_create(
            customer=user,
        )

        # One restaurant per cart
        first_item = cart.items.select_related(
            "menu_item__restaurant"
        ).first()

        if (
            first_item and
            first_item.menu_item.restaurant != menu_item.restaurant
        ):
            raise ValidationError(
                {
                    "restaurant":
                    (
                        "You can only order from one restaurant at a time."
                    )
                }
            )

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            menu_item=menu_item,
            defaults={
                "quantity": quantity,
                "special_instruction": special_instruction,
            },
        )

        if not created:

            new_quantity = cart_item.quantity + quantity

            if new_quantity > menu_item.stock:
                raise ValidationError(
                    {
                        "quantity":
                        (
                            "Requested quantity exceeds available stock."
                        )
                    }
                )

            cart_item.quantity = new_quantity

            if special_instruction:
                cart_item.special_instruction = special_instruction

            cart_item.save()

        return cart

    @staticmethod
    @transaction.atomic
    def update_quantity(
        *,
        cart_item,
        quantity,
    ):

        if quantity > cart_item.menu_item.stock:
            raise ValidationError(
                {
                    "quantity":
                    (
                        "Requested quantity exceeds available stock."
                    )
                }
            )

        cart_item.quantity = quantity
        cart_item.save()

        return cart_item

    @staticmethod
    @transaction.atomic
    def remove_item(
        *,
        cart_item,
    ):
        cart_item.delete()

    @staticmethod
    @transaction.atomic
    def clear_cart(
        *,
        cart,
    ):
        cart.items.all().delete()