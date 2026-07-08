from django.contrib import admin

from .models import (
    Order,
    OrderItem,
)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = (
        "menu_item_name",
        "menu_item_price",
        "quantity",
        "total_price",
        "special_instruction",
    )


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "customer",
        "restaurant",
        "status",
        "total",
        "created_at",
    )

    list_filter = (
        "status",
        "restaurant",
        "created_at",
    )

    search_fields = (
        "customer__email",
        "restaurant__name",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = (
        "-created_at",
    )

    inlines = [
        OrderItemInline,
    ]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "order",
        "menu_item_name",
        "quantity",
        "total_price",
    )

    search_fields = (
        "menu_item_name",
    )

    ordering = (
        "id",
    )