from django.db import migrations
from django.utils.text import slugify

def add_starter_categories(apps, schema_editor):
    Category = apps.get_model("catalogue", "Category")
    def category_slug(name, parent):
        base = slugify(f"{parent.name}-{name}" if parent else name) or "category"
        slug, suffix = base, 2
        while Category.objects.filter(slug=slug).exists():
            slug, suffix = f"{base}-{suffix}", suffix + 1
        return slug
    for name, icon, children in [
        ("Bikes", "🏍", []), ("Cars", "🚘", []),
        ("Clothing", "✦", ["Men's Clothing", "Women's Clothing", "Accessories"]),
        ("Electronic Gadgets", "◈", ["Phones", "Laptops", "Accessories", "Other Gadgets"]),
        ("Land", "⌂", ["Residential Land", "Commercial Land", "Agricultural Land"]),
    ]:
        parent, created = Category.objects.get_or_create(name=name, parent=None, defaults={"icon": icon, "is_active": True, "slug": category_slug(name, None)})
        for child in children:
            Category.objects.get_or_create(name=child, parent=parent, defaults={"is_active": True, "slug": category_slug(child, parent)})

class Migration(migrations.Migration):
    dependencies = [("catalogue", "0001_initial")]
    operations = [migrations.RunPython(add_starter_categories, migrations.RunPython.noop)]
