from django.contrib import admin

from .models import Category, MenuItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "restaurant",
        "created_at",
    )

    search_fields = (
        "name",
        "restaurant__name",
    )

    list_filter = (
        "restaurant",
    )

    ordering = (
        "name",
    )


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "restaurant",
        "category",
        "price",
        "stock",
        "is_available",
        "is_vegetarian",
        "is_vegan",
        "is_spicy",
    )

    search_fields = (
        "name",
        "restaurant__name",
        "category__name",
    )

    list_filter = (
        "restaurant",
        "category",
        "is_available",
        "is_vegetarian",
        "is_vegan",
        "is_spicy",
    )

    ordering = (
        "name",
    )