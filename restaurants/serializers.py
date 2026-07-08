from rest_framework import serializers

from .models import Restaurant


class RestaurantSerializer(serializers.ModelSerializer):
    """
    Serializer for listing and retrieving restaurants.
    """

    owner = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Restaurant

        fields = (
            "id",
            "owner",
            "name",
            "description",
            "logo",
            "cover_image",
            "phone",
            "email",
            "address",
            "city",
            "state",
            "country",
            "zipcode",
            "opening_time",
            "closing_time",
            "is_open",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "owner",
            "created_at",
            "updated_at",
        )


class RestaurantCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating a restaurant.
    """

    class Meta:
        model = Restaurant

        exclude = (
            "owner",
        )

    def validate(self, attrs):
        request = self.context["request"]

        # One restaurant per owner
        if Restaurant.objects.filter(owner=request.user).exists():
            raise serializers.ValidationError(
                "You already own a restaurant."
            )

        # Opening time must be before closing time
        if attrs["opening_time"] >= attrs["closing_time"]:
            raise serializers.ValidationError(
                {
                    "closing_time": "Closing time must be later than opening time."
                }
            )

        return attrs

    # def create(self, validated_data):
    #     request = self.context["request"]

    #     restaurant = Restaurant.objects.create(
    #         owner=request.user,
    #         **validated_data,
    #     )

    #     return restaurant


class RestaurantUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating restaurant details.
    """

    class Meta:
        model = Restaurant

        exclude = (
            "owner",
        )

    def validate(self, attrs):
        opening_time = attrs.get(
            "opening_time",
            self.instance.opening_time,
        )

        closing_time = attrs.get(
            "closing_time",
            self.instance.closing_time,
        )

        if opening_time >= closing_time:
            raise serializers.ValidationError(
                {
                    "closing_time": "Closing time must be later than opening time."
                }
            )

        return attrs