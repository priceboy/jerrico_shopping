from django.core.management.base import BaseCommand, CommandError
from catalogue.models import Category, Product

DEMO_PRODUCTS = [
    {"name": "City Commuter Bicycle", "slug": "demo-city-commuter-bicycle", "category": "Bikes", "subcategory": None, "price": "185000", "image": "storefront/demo/bike.svg", "description": "Illustrative sample listing for the Bikes collection. Replace this demo listing and price with your real product details before launch."},
    {"name": "Compact City Car", "slug": "demo-compact-city-car", "category": "Cars", "subcategory": None, "price": "8750000", "image": "storefront/demo/car.svg", "description": "Illustrative sample listing for the Cars collection. Replace this demo listing and price with your real product details before launch."},
    {"name": "Everyday Blue Jacket", "slug": "demo-everyday-blue-jacket", "category": "Clothing", "subcategory": "Men's Clothing", "price": "38000", "image": "storefront/demo/clothing.svg", "description": "Illustrative sample listing for the Clothing collection. Replace this demo listing and price with your real product details before launch."},
    {"name": "Smartphone · 128 GB", "slug": "demo-smartphone-128gb", "category": "Electronic Gadgets", "subcategory": "Phones", "price": "125000", "image": "storefront/demo/gadget.svg", "description": "Illustrative sample listing for the Electronic Gadgets collection. Replace this demo listing and price with your real product details before launch."},
    {"name": "Residential Land Plot", "slug": "demo-residential-land-plot", "category": "Land", "subcategory": "Residential Land", "price": "4500000", "image": "storefront/demo/land.svg", "description": "Illustrative sample listing for the Land collection. Replace this demo listing and price with your real product details before launch."},
]

class Command(BaseCommand):
    help = "Add clearly labeled demo products and local illustrations to preview the storefront."
    def handle(self, *args, **options):
        missing = [item["category"] for item in DEMO_PRODUCTS if not Category.objects.filter(name=item["category"], parent__isnull=True).exists()]
        if missing:
            raise CommandError("Run migrations first so the starter categories exist.")
        for index, item in enumerate(DEMO_PRODUCTS):
            category = Category.objects.get(name=item["category"], parent__isnull=True)
            subcategory = Category.objects.filter(name=item["subcategory"], parent=category).first() if item["subcategory"] else None
            Product.objects.update_or_create(slug=item["slug"], defaults={
                "name": item["name"], "description": item["description"], "price": item["price"],
                "category": category, "subcategory": subcategory, "availability": "available",
                "is_featured": index == 0, "is_published": True, "is_demo": True, "demo_image": item["image"],
            })
        self.stdout.write(self.style.SUCCESS(f"Loaded {len(DEMO_PRODUCTS)} demo products."))
