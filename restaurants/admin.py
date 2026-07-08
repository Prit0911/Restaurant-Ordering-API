from django.contrib import admin

from .models import Restaurant


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    """
    Admin configuration for Restaurant model.
    """

    list_display = (
        "id",
        "name",
        "owner",
        "city",
        "state",
        "country",
        "is_open",
        "created_at",
    )

    list_filter = (
        "is_open",
        "city",
        "state",
        "country",
    )

    search_fields = (
        "name",
        "owner__email",
        "owner__username",
        "city",
    )

    ordering = (
        "-created_at",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (
        (
            "Restaurant Information",
            {
                "fields": (
                    "owner",
                    "name",
                    "description",
                    "logo",
                    "cover_image",
                )
            },
        ),
        (
            "Contact Information",
            {
                "fields": (
                    "phone",
                    "email",
                )
            },
        ),
        (
            "Location",
            {
                "fields": (
                    "address",
                    "city",
                    "state",
                    "country",
                    "zipcode",
                )
            },
        ),
        (
            "Business Hours",
            {
                "fields": (
                    "opening_time",
                    "closing_time",
                    "is_open",
                )
            },
        ),
        (
            "Timestamps",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )