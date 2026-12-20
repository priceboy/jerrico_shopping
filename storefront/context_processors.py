from catalogue.models import Category, SiteSettings
def store_settings(request):
    return {"store": SiteSettings.load(), "nav_categories": Category.objects.filter(parent__isnull=True, is_active=True).prefetch_related("children").order_by("sort_order", "name")}
