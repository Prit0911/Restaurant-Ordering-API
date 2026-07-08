from rest_framework import viewsets
from .filters import MenuItemFilter

from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
)

from common.permissions import (
    IsRestaurantOwner,
    IsOwnerOrReadOnly,
)

from .models import Category, MenuItem
from .serializers import (
	CategorySerializer,
    CategoryCreateSerializer,
    CategoryUpdateSerializer,
    MenuItemSerializer,
    MenuItemCreateSerializer,
    MenuItemUpdateSerializer,
)

class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Category CRUD operations.
    """

    queryset = Category.objects.select_related(
        "restaurant",
        "restaurant__owner",
    )

    def get_serializer_class(self):

        if self.action == "create":
            return CategoryCreateSerializer

        if self.action in ["update", "partial_update"]:
            return CategoryUpdateSerializer

        return CategorySerializer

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

    def get_queryset(self):
        return Category.objects.select_related(
            "restaurant",
            "restaurant__owner",
        )

class MenuItemViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Menu Item CRUD operations.
    """

    queryset = MenuItem.objects.select_related(
        "restaurant",
        "restaurant__owner",
        "category",
    )

    filterset_class = MenuItemFilter

    search_fields = (
        "name",
        "description",
    )

    ordering_fields = (
        "price",
        "name",
        "created_at",
    )

    ordering = (
        "name",
    )

    def get_serializer_class(self):

        if self.action == "create":
            return MenuItemCreateSerializer

        if self.action in ["update", "partial_update"]:
            return MenuItemUpdateSerializer

        return MenuItemSerializer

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

    def get_queryset(self):
        return MenuItem.objects.select_related(
            "restaurant",
            "restaurant__owner",
            "category",
        )