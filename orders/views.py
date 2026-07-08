from drf_spectacular.utils import extend_schema
from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.exceptions import MethodNotAllowed
# Ensure you import your authentication backend
from rest_framework_simplejwt.authentication import JWTAuthentication 

from .models import Order
from .serializers import (
    OrderSerializer,
    CreateOrderSerializer,
    UpdateOrderStatusSerializer,
)
from .services import OrderService


@extend_schema(tags=["Orders"])
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related(
        "items",
    ).select_related(
        "customer",
        "restaurant",
        "delivery_partner",
    )

    permission_classes = [IsAuthenticated]
    # FIX 4: Explicitly telling Django REST Framework to look for Bearer JWT Tokens
    authentication_classes = [JWTAuthentication] 

    def get_queryset(self):
        user = self.request.user

        if user.is_customer:
            return self.queryset.filter(customer=user)

        if user.is_restaurant_owner:
            return self.queryset.filter(restaurant__owner=user)

        if user.is_delivery_partner:
            return self.queryset.filter(delivery_partner=user)

        # FIX 5: Use .all() to provide a safe, fresh clone for Admin/Superusers
        return self.queryset.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateOrderSerializer

        if self.action in ["update", "partial_update"]:
            return UpdateOrderStatusSerializer

        return OrderSerializer

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        order = OrderService.create_order(
            customer=request.user,
            **serializer.validated_data,
        )

        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED,
        )

    # FIX 6: Raise MethodNotAllowed to force users to use PATCH instead of broken full PUT updates
    def update(self, request, *args, **kwargs):
        raise MethodNotAllowed("PUT", detail="Use PATCH to update order status.")

    def partial_update(self, request, *args, **kwargs):
        order = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        OrderService.update_status(
            order=order,
            status=serializer.validated_data["status"],
        )

        return Response(OrderSerializer(order).data)

# from drf_spectacular.utils import extend_schema

# from rest_framework import status
# from rest_framework import viewsets
# from rest_framework.permissions import IsAuthenticated
# from rest_framework.response import Response

# from .models import Order
# from .serializers import (
#     OrderSerializer,
#     CreateOrderSerializer,
#     UpdateOrderStatusSerializer,
# )
# from .services import OrderService


# @extend_schema(tags=["Orders"])
# class OrderViewSet(viewsets.ModelViewSet):
#     """
#     ViewSet for Order operations.
#     """

#     queryset = Order.objects.prefetch_related(
#         "items",
#     ).select_related(
#         "customer",
#         "restaurant",
#         "delivery_partner",
#     )

#     permission_classes = [IsAuthenticated]

#     def get_queryset(self):

#         user = self.request.user

#         # Customer
#         if user.is_customer:
#             return self.queryset.filter(
#                 customer=user,
#             )

#         # Restaurant Owner
#         if user.is_restaurant_owner:
#             return self.queryset.filter(
#                 restaurant__owner=user,
#             )

#         # Delivery Partner
#         if user.is_delivery_partner:
#             return self.queryset.filter(
#                 delivery_partner=user,
#             )

#         # Admin
#         return self.queryset

#     def get_serializer_class(self):

#         if self.action == "create":
#             return CreateOrderSerializer

#         if self.action in [
#             "update",
#             "partial_update",
#         ]:
#             return UpdateOrderStatusSerializer

#         return OrderSerializer

#     def create(self, request):

#         serializer = self.get_serializer(
#             data=request.data,
#         )

#         serializer.is_valid(
#             raise_exception=True,
#         )

#         order = OrderService.create_order(
#             customer=request.user,
#             **serializer.validated_data,
#         )

#         return Response(
#             OrderSerializer(order).data,
#             status=status.HTTP_201_CREATED,
#         )

#     def partial_update(self, request, *args, **kwargs):

#         order = self.get_object()

#         serializer = self.get_serializer(
#             data=request.data,
#         )

#         serializer.is_valid(
#             raise_exception=True,
#         )

#         OrderService.update_status(
#             order=order,
#             status=serializer.validated_data["status"],
#         )

#         return Response(
#             OrderSerializer(order).data,
#         )