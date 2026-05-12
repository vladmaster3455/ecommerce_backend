from django.db.models import Avg, Q

from .models import Product


class ProductSearchService:
    @staticmethod
    def search(params):
        queryset = Product.objects.select_related("category").annotate(avg_rating=Avg("reviews__rating"))
        query = params.get("q")
        min_price = params.get("min_price")
        max_price = params.get("max_price")
        in_stock = params.get("in_stock")

        if query:
            queryset = queryset.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(sku__icontains=query))
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        if in_stock in ("true", "1"):
            queryset = queryset.filter(stock__gt=0)
        return queryset
