from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"), path("products/", views.product_list, name="product_list"),
    path("products/<slug:slug>/", views.product_detail, name="product_detail"), path("categories/<slug:slug>/", views.category_detail, name="category_detail"),
    path("dashboard/", views.dashboard, name="dashboard"), path("dashboard/products/", views.manage_products, name="manage_products"),
    path("dashboard/products/add/", views.product_edit, name="product_add"), path("dashboard/products/<int:pk>/edit/", views.product_edit, name="product_edit"),
    path("dashboard/products/<int:pk>/delete/", views.product_delete, name="product_delete"), path("dashboard/images/<int:pk>/delete/", views.image_delete, name="image_delete"),
    path("dashboard/images/<int:pk>/primary/", views.image_primary, name="image_primary"),
    path("dashboard/categories/", views.manage_categories, name="manage_categories"), path("dashboard/categories/add/", views.category_edit, name="category_add"),
    path("dashboard/categories/<int:pk>/edit/", views.category_edit, name="category_edit"), path("dashboard/categories/<int:pk>/delete/", views.category_delete, name="category_delete"),
    path("dashboard/settings/", views.settings_edit, name="settings_edit"),
]
