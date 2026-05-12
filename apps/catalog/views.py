from rest_framework import permissions, viewsets

from apps.common.permissions import IsAdminOrReadOnly

from .models import Category, Product, Review, Wishlist
from .serializers import CategorySerializer, ProductSerializer, ReviewSerializer, WishlistSerializer
from .services import ProductSearchService


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    search_fields = ("name",)


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_fields = ("category", "is_active")
    search_fields = ("name", "description", "sku")
    ordering_fields = ("price", "created_at", "stock")

    def get_queryset(self):
        return ProductSearchService.search(self.request.query_params)


class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Review.objects.select_related("product", "user").filter(product_id=self.kwargs.get("product_pk"))

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, product_id=self.kwargs.get("product_pk"))


class WishlistViewSet(viewsets.ModelViewSet):
    serializer_class = WishlistSerializer

    def get_queryset(self):
        return Wishlist.objects.select_related("product").filter(user=self.request.user)
