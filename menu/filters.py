import django_filters

from .models import MenuItem


class MenuItemFilter(django_filters.FilterSet):
    """
    Filters for Menu Items.
    """

    price_min = django_filters.NumberFilter(
        field_name="price",
        lookup_expr="gte",
    )

    price_max = django_filters.NumberFilter(
        field_name="price",
        lookup_expr="lte",
    )

    class Meta:
        model = MenuItem

        fields = {
            "restaurant": ["exact"],
            "category": ["exact"],
            "is_available": ["exact"],
            "is_vegetarian": ["exact"],
            "is_vegan": ["exact"],
            "is_spicy": ["exact"],
        }