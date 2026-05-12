from django.shortcuts import get_object_or_404
from rest_framework import status, views
from rest_framework.response import Response

from .models import CartItem
from .serializers import AddCartItemSerializer, CartSerializer
from .services import CartService


class CartView(views.APIView):
    def get(self, request):
        cart = CartService.get_cart(request.user)
        return Response(CartSerializer(cart).data)


class AddCartItemView(views.APIView):
    def post(self, request):
        serializer = AddCartItemSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        cart = CartService.get_cart(request.user)
        return Response(CartSerializer(cart).data, status=status.HTTP_201_CREATED)


class RemoveCartItemView(views.APIView):
    def delete(self, request, item_id):
        cart = CartService.get_cart(request.user)
        item = get_object_or_404(CartItem, id=item_id, cart=cart)
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
