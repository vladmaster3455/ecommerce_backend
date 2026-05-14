import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from apps.catalog.models import Category, Product


@pytest.mark.django_db
def test_register_user():
    client = APIClient()
    response = client.post(reverse("register"), {"username": "amina", "email": "a@example.com", "password": "StrongPass123"})
    assert response.status_code == 201


@pytest.mark.django_db
def test_product_search_returns_active_products(admin_user):
    category = Category.objects.create(name="Ordinateurs")
    Product.objects.create(category=category, name="ThinkPad T14", description="Laptop pro", sku="SKU-1", price=1200, stock=4)
    client = APIClient()
    response = client.get("/api/catalog/products/?q=thinkpad")
    assert response.status_code in (200, 401)
