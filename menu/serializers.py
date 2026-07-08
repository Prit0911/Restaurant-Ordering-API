from rest_framework import serializers

from restaurants.models import Restaurant
from .models import Category, MenuItem


class CategorySerializer(serializers.ModelSerializer):
    """
    Serializer for listing and retrieving categories.
    """

    restaurant = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Category

        fields = (
            "id",
            "restaurant",
            "name",
            "description",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "restaurant",
            "created_at",
            "updated_at",
        )


class CategoryCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating categories.
    """

    class Meta:
        model = Category

        fields = (
            "restaurant",
            "name",
            "description",
        )

    def validate(self, attrs):
        request = self.context["request"]
        restaurant = attrs["restaurant"]

        # Restaurant must belong to logged-in owner
        if restaurant.owner != request.user:
            raise serializers.ValidationError(
                "You can only create categories for your own restaurant."
            )

        # Prevent duplicate category names
        if Category.objects.filter(
            restaurant=restaurant,
            name__iexact=attrs["name"],
        ).exists():
            raise serializers.ValidationError(
                {
                    "name": "Category with this name already exists."
                }
            )

        return attrs


class CategoryUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating categories.
    """

    class Meta:
        model = Category

        fields = (
            "name",
            "description",
        )

    def validate(self, attrs):

        name = attrs.get(
            "name",
            self.instance.name,
        )

        if Category.objects.filter(
            restaurant=self.instance.restaurant,
            name__iexact=name,
        ).exclude(
            pk=self.instance.pk,
        ).exists():
            raise serializers.ValidationError(
                {
                    "name": "Category with this name already exists."
                }
            )

        return attrs

class MenuItemSerializer(serializers.ModelSerializer):
    """
    Serializer for listing and retrieving menu items.
    """

    restaurant = serializers.StringRelatedField(read_only=True)
    category = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = MenuItem

        fields = (
            "id",
            "restaurant",
            "category",
            "name",
            "description",
            "price",
            "image",
            "preparation_time",
            "stock",
            "is_available",
            "is_vegetarian",
            "is_vegan",
            "is_spicy",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "created_at",
            "updated_at",
        )


class MenuItemCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating menu items.
    """

    class Meta:
        model = MenuItem

        fields = (
            "restaurant",
            "category",
            "name",
            "description",
            "price",
            "image",
            "preparation_time",
            "stock",
            "is_available",
            "is_vegetarian",
            "is_vegan",
            "is_spicy",
        )

    def validate(self, attrs):

        request = self.context["request"]

        restaurant = attrs["restaurant"]
        category = attrs["category"]

        # Restaurant ownership
        if restaurant.owner != request.user:
            raise serializers.ValidationError(
                "You can only add menu items to your own restaurant."
            )

        # Category belongs to restaurant
        if category.restaurant != restaurant:
            raise serializers.ValidationError(
                {
                    "category": "Category does not belong to the selected restaurant."
                }
            )

        # Preparation time
        if attrs["preparation_time"] <= 0:
            raise serializers.ValidationError(
                {
                    "preparation_time": "Preparation time must be greater than zero."
                }
            )

        # Duplicate menu item
        if MenuItem.objects.filter(
            restaurant=restaurant,
            name__iexact=attrs["name"],
        ).exists():
            raise serializers.ValidationError(
                {
                    "name": "Menu item with this name already exists."
                }
            )

        return attrs


class MenuItemUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating menu items.
    """

    class Meta:
        model = MenuItem

        fields = (
            "category",
            "name",
            "description",
            "price",
            "image",
            "preparation_time",
            "stock",
            "is_available",
            "is_vegetarian",
            "is_vegan",
            "is_spicy",
        )

    def validate(self, attrs):

        restaurant = self.instance.restaurant

        category = attrs.get(
            "category",
            self.instance.category,
        )

        if category.restaurant != restaurant:
            raise serializers.ValidationError(
                {
                    "category": "Category must belong to the same restaurant."
                }
            )

        name = attrs.get(
            "name",
            self.instance.name,
        )

        if MenuItem.objects.filter(
            restaurant=restaurant,
            name__iexact=name,
        ).exclude(
            pk=self.instance.pk,
        ).exists():
            raise serializers.ValidationError(
                {
                    "name": "Menu item with this name already exists."
                }
            )

        preparation_time = attrs.get(
            "preparation_time",
            self.instance.preparation_time,
        )

        if preparation_time <= 0:
            raise serializers.ValidationError(
                {
                    "preparation_time": "Preparation time must be greater than zero."
                }
            )

        return attrs