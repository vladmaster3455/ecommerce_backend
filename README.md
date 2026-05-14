# E-commerce Backend API

Backend Django REST Framework pour une plateforme e-commerce modulaire : catalogue, panier, commandes, paiement simulé, avis, wishlist et gestion de stock.

## Stack

- Python 3.12, Django 5
- Django REST Framework + SimpleJWT (authentification JWT)
- PostgreSQL 16
- Docker Compose
- drf-spectacular pour la documentation Swagger/OpenAPI
- pytest + pytest-django pour les tests API
- CI GitHub Actions (tests sur PostgreSQL)

## Structure du projet

```
ecommerce_backend/
├── apps/
│   ├── accounts/   # inscription, profil utilisateur, JWT
│   ├── catalog/    # produits, catégories, recherche, filtres, avis, wishlist
│   ├── cart/       # panier persistant par utilisateur
│   ├── orders/     # checkout transactionnel, décrementation de stock, paiement simulé
│   └── common/     # pagination, permissions, gestion d'erreurs
├── config/         # settings, urls, wsgi/asgi
├── tests/          # tests API
├── docker-compose.yml
├── Dockerfile
└── .env.example
```

## Installation

Avec Docker Compose (recommandé) :

```bash
cp .env.example .env
docker compose up --build
```

Sans Docker (développement local) :

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Variables d'environnement

Copier `.env.example` vers `.env` puis adapter les valeurs.

| Variable | Description | Défaut |
|---|---|---|
| `DJANGO_SECRET_KEY` | Clé secrète Django | `change-me` |
| `DJANGO_DEBUG` | Mode debug | `true` |
| `DJANGO_ALLOWED_HOSTS` | Hôtes autorisés, séparés par des virgules | `localhost,127.0.0.1` |
| `POSTGRES_DB` | Nom de la base | `ecommerce_db` |
| `POSTGRES_USER` | Utilisateur PostgreSQL | `postgres` |
| `POSTGRES_PASSWORD` | Mot de passe PostgreSQL | `postgres` |
| `POSTGRES_HOST` | Hôte PostgreSQL | `db` |
| `POSTGRES_PORT` | Port PostgreSQL | `5432` |

## Endpoints principaux

| Méthode | URL | Description |
|---|---|---|
| POST | `/api/auth/token/` | Obtenir un JWT (access + refresh) |
| POST | `/api/auth/token/refresh/` | Rafraîchir le JWT |
| POST | `/api/accounts/register/` | Inscription |
| GET | `/api/accounts/me/` | Profil de l'utilisateur connecté |
| GET/POST | `/api/catalog/categories/` | Lister / créer des catégories |
| GET/POST | `/api/catalog/products/` | Lister (recherche, filtres, pagination) / créer un produit |
| GET | `/api/catalog/products/?q=&min_price=&max_price=&in_stock=` | Recherche et filtres |
| GET/POST | `/api/catalog/products/{id}/reviews/` | Avis sur un produit |
| GET/POST | `/api/catalog/wishlist/` | Wishlist de l'utilisateur |
| GET | `/api/cart/` | Contenu du panier |
| POST | `/api/cart/items/` | Ajouter un article au panier |
| DELETE | `/api/cart/items/{item_id}/` | Retirer un article du panier |
| GET | `/api/orders/` | Commandes de l'utilisateur |
| POST | `/api/orders/checkout/` | Créer une commande depuis le panier |
| POST | `/api/orders/{id}/pay/` | Payer une commande (paiement simulé) |
| GET | `/api/docs/` | Documentation Swagger interactive |
| GET | `/api/schema/` | Schéma OpenAPI |

Toutes les routes sous `/api/` (hors register et token) nécessitent un JWT : envoyer le header `Authorization: Bearer <access_token>`.

## Tests

```bash
pytest
```

La CI (GitHub Actions) exécute `pytest` avec PostgreSQL sur chaque push et pull request.

## Commandes utiles

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
pytest
```
