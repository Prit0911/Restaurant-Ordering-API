from django.contrib import admin

from .models import Cart, CartItem


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "created_at",
        "updated_at",
    )

    search_fields = (
        "customer__email",
        "customer__username",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = [CartItemInline]


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "cart",
        "menu_item",
        "quantity",
    )

    search_fields = (
        "menu_item__name",
        "cart__customer__email",
    )

    list_filter = (
        "menu_item__restaurant",
    )