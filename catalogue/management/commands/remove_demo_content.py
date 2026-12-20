from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from catalogue.models import Product

DEMO_ASSETS = ["bike.svg", "car.svg", "clothing.svg", "gadget.svg", "land.svg"]

class Command(BaseCommand):
    help = "Permanently remove demo products and their local illustration assets before launch."
    def add_arguments(self, parser):
        parser.add_argument("--confirm", action="store_true", help="Confirm permanent removal of demo catalogue content.")
    def handle(self, *args, **options):
        if not options["confirm"]:
            raise CommandError("This deletes demo listings and assets. Rerun with --confirm to proceed.")
        count, _ = Product.objects.filter(is_demo=True).delete()
        asset_dir = (settings.BASE_DIR / "static" / "storefront" / "demo").resolve()
        expected_dir = (settings.BASE_DIR.resolve() / "static" / "storefront" / "demo").resolve()
        if asset_dir != expected_dir:
            raise CommandError("Demo asset directory did not resolve to the project demo folder.")
        removed = 0
        for name in DEMO_ASSETS:
            asset = (asset_dir / name).resolve()
            if asset.parent == asset_dir and asset.is_file():
                asset.unlink()
                removed += 1
        self.stdout.write(self.style.SUCCESS(f"Removed {count} demo database entries and {removed} demo image files."))
