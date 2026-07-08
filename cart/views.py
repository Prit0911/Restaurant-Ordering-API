from django.shortcuts import get_object_or_404

from drf_spectacular.utils import (
    extend_schema,
    OpenApiResponse,
)

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Cart, CartItem
from .serializers import (
    CartSerializer,
    AddToCartSerializer,
    UpdateCartItemSerializer,
)
from .services import CartService


@extend_schema(
    tags=["Cart"],
    responses=CartSerializer,
)
class CartView(APIView):
    """
    Retrieve the authenticated user's cart.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):

        cart, _ = Cart.objects.get_or_create(
            customer=request.user,
        )

        serializer = CartSerializer(cart)

        return Response(serializer.data)


@extend_schema(
    tags=["Cart"],
    request=AddToCartSerializer,
    responses={
        200: CartSerializer,
        400: OpenApiResponse(description="Validation Error"),
    },
)
class AddToCartView(APIView):
    """
    Add an item to the cart.
    """

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = AddToCartSerializer(
            data=request.data,
        )

        serializer.is_valid(
            raise_exception=True,
        )

        cart = CartService.add_item(
            user=request.user,
            **serializer.validated_data,
        )

        return Response(
            CartSerializer(cart).data,
            status=status.HTTP_200_OK,
        )


@extend_schema(
    tags=["Cart"],
    request=UpdateCartItemSerializer,
    responses=CartSerializer,
)
class UpdateCartItemView(APIView):
    """
    Update cart item quantity.
    """

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        cart_item = get_object_or_404(
            CartItem,
            pk=pk,
            cart__customer=request.user,
        )

        serializer = UpdateCartItemSerializer(
            data=request.data,
        )

        serializer.is_valid(
            raise_exception=True,
        )

        CartService.update_quantity(
            cart_item=cart_item,
            quantity=serializer.validated_data["quantity"],
        )

        return Response(
            CartSerializer(cart_item.cart).data
        )


@extend_schema(
    tags=["Cart"],
    responses={204: None},
)
class RemoveCartItemView(APIView):
    """
    Remove one item from cart.
    """

    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):

        cart_item = get_object_or_404(
            CartItem,
            pk=pk,
            cart__customer=request.user,
        )

        CartService.remove_item(
            cart_item=cart_item,
        )

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )


@extend_schema(
    tags=["Cart"],
    responses={204: None},
)
class ClearCartView(APIView):
    """
    Remove all items from cart.
    """

    permission_classes = [IsAuthenticated]

    def delete(self, request):

        cart = get_object_or_404(
            Cart,
            customer=request.user,
        )

        CartService.clear_cart(
            cart=cart,
        )

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )