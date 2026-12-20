from django.contrib import admin
from .models import Category, Product, ProductImage, SiteSettings
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent", "is_active", "sort_order")
    list_filter = ("is_active",)
    search_fields = ("name",)
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "availability", "is_featured", "is_published", "is_demo", "created_at")
    list_filter = ("is_published", "is_featured", "is_demo", "availability", "category")
    search_fields = ("name", "description")
    list_editable = ("availability", "is_featured", "is_published")
    class ProductImageInline(admin.TabularInline):
        model = ProductImage
        extra = 1
    inlines = [ProductImageInline]
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request): return not SiteSettings.objects.exists()
    def has_delete_permission(self, request, obj=None): return False
