from rest_framework import viewsets
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
)

from common.permissions import (
    IsRestaurantOwner,
    IsOwnerOrReadOnly,
)

from .models import Restaurant
from .serializers import (
    RestaurantSerializer,
    RestaurantCreateSerializer,
    RestaurantUpdateSerializer,
)


class RestaurantViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Restaurant CRUD operations.
    """

    queryset = Restaurant.objects.all()

    def get_serializer_class(self):

        if self.action == "create":
            return RestaurantCreateSerializer

        if self.action in ["update", "partial_update"]:
            return RestaurantUpdateSerializer

        return RestaurantSerializer

    def get_permissions(self):

        if self.action in ["list", "retrieve"]:
            permission_classes = [AllowAny]

        elif self.action == "create":
            permission_classes = [
                IsAuthenticated,
                IsRestaurantOwner,
            ]

        else:
            permission_classes = [
                IsAuthenticated,
                IsOwnerOrReadOnly,
            ]

        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)