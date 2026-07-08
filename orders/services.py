from decimal import Decimal
from django.db import transaction
from django.db.models import F
from rest_framework.exceptions import ValidationError
from cart.models import Cart
from .models import Order, OrderItem

class OrderService:
    DELIVERY_FEE = Decimal("40.00")
    TAX_PERCENTAGE = Decimal("0.05")

    @staticmethod
    @transaction.atomic
    def create_order(*, customer, delivery_address, notes=""):
        try:
            # Added select_for_update to lock the row and prevent race conditions
            cart = Cart.objects.prefetch_related(
                "items__menu_item"
            ).select_for_update().get(customer=customer)
        except Cart.DoesNotExist:
            raise ValidationError({"cart": "Cart not found."})

        cart_items = cart.items.all()
        if not cart_items.exists():
            raise ValidationError({"cart": "Cart is empty."})

        # FIX 1: Validate all items belong to the same restaurant
        restaurant_ids = set(item.menu_item.restaurant_id for item in cart_items)
        if len(restaurant_ids) > 1:
            raise ValidationError({"cart": "Cannot order from multiple restaurants at once."})
        
        restaurant = cart_items.first().menu_item.restaurant

        # FIX 2: Explicitly block checkout if items are out of stock
        for item in cart_items:
            if item.menu_item.stock < item.quantity:
                raise ValidationError({
                    "stock": f"Not enough stock for {item.menu_item.name}. Available: {item.menu_item.stock}"
                })

        subtotal = sum(item.menu_item.price * item.quantity for item in cart_items)
        tax = subtotal * OrderService.TAX_PERCENTAGE
        total = subtotal + tax + OrderService.DELIVERY_FEE

        order = Order.objects.create(
            customer=customer,
            restaurant=restaurant,
            delivery_address=delivery_address,
            notes=notes,
            subtotal=subtotal,
            tax=tax,
            delivery_fee=OrderService.DELIVERY_FEE,
            total=total,
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                menu_item_name=item.menu_item.name,
                menu_item_price=item.menu_item.price,
                quantity=item.quantity,
                special_instruction=item.special_instruction,
                total_price=item.menu_item.price * item.quantity,
            )

            # FIX 3: Atomic stock reduction using database-level F() expressions
            menu_item = item.menu_item
            menu_item.stock = F('stock') - item.quantity
            menu_item.save(update_fields=['stock'])

        cart.items.all().delete()
        return order

    @staticmethod
    def update_status(*, order, status):
        order.status = status
        order.save(update_fields=['status'])
        return order


# from decimal import Decimal

# from django.db import transaction
# from rest_framework.exceptions import ValidationError

# from cart.models import Cart
# from .models import (
#     Order,
#     OrderItem,
# )


# class OrderService:
#     """
#     Business logic for creating and managing orders.
#     """

#     DELIVERY_FEE = Decimal("40.00")
#     TAX_PERCENTAGE = Decimal("0.05")      # 5%

#     @staticmethod
#     @transaction.atomic
#     def create_order(
#         *,
#         customer,
#         delivery_address,
#         notes="",
#     ):

#         try:
#             cart = Cart.objects.prefetch_related(
#                 "items__menu_item"
#             ).get(customer=customer)

#         except Cart.DoesNotExist:
#             raise ValidationError(
#                 {
#                     "cart": "Cart not found."
#                 }
#             )

#         cart_items = cart.items.all()

#         if not cart_items.exists():
#             raise ValidationError(
#                 {
#                     "cart": "Cart is empty."
#                 }
#             )

#         restaurant = cart_items.first().menu_item.restaurant

#         subtotal = Decimal("0.00")

#         for item in cart_items:
#             subtotal += (
#                 item.menu_item.price * item.quantity
#             )

#         tax = subtotal * OrderService.TAX_PERCENTAGE

#         total = (
#             subtotal +
#             tax +
#             OrderService.DELIVERY_FEE
#         )

#         order = Order.objects.create(
#             customer=customer,
#             restaurant=restaurant,
#             delivery_address=delivery_address,
#             notes=notes,
#             subtotal=subtotal,
#             tax=tax,
#             delivery_fee=OrderService.DELIVERY_FEE,
#             total=total,
#         )

#         for item in cart_items:

#             OrderItem.objects.create(
#                 order=order,
#                 menu_item_name=item.menu_item.name,
#                 menu_item_price=item.menu_item.price,
#                 quantity=item.quantity,
#                 special_instruction=item.special_instruction,
#                 total_price=(
#                     item.menu_item.price *
#                     item.quantity
#                 ),
#             )

#             # Reduce stock
#             menu_item = item.menu_item
#             menu_item.stock -= item.quantity
#             menu_item.save()

#         # Empty cart after successful checkout
#         cart.items.all().delete()

#         return order

#     @staticmethod
#     def update_status(
#         *,
#         order,
#         status,
#     ):

#         order.status = status
#         order.save()

#         return order