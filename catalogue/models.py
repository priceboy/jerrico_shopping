from django.core.validators import FileExtensionValidator, MinValueValidator
from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    parent = models.ForeignKey("self", null=True, blank=True, related_name="children", on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=40, blank=True, help_text="An emoji or short symbol")
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name_plural = "categories"
    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name) or "category"
            slug, suffix = base, 2
            while Category.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug, suffix = f"{base}-{suffix}", suffix + 1
            self.slug = slug
        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.parent.name} / {self.name}" if self.parent_id else self.name

class Product(models.Model):
    class Availability(models.TextChoices):
        AVAILABLE = "available", "Available"
        UNAVAILABLE = "unavailable", "Unavailable"
    name = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    category = models.ForeignKey(Category, related_name="products", on_delete=models.PROTECT)
    subcategory = models.ForeignKey(Category, related_name="subcategory_products", null=True, blank=True, on_delete=models.SET_NULL)
    availability = models.CharField(max_length=12, choices=Availability.choices, default=Availability.AVAILABLE)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    is_demo = models.BooleanField(default=False, help_text="Mark this as temporary sample content for the local demo.")
    demo_image = models.CharField(max_length=160, blank=True, help_text="Project static image path used for seeded demo listings.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["-created_at"]
    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name) or "product"
            slug, suffix = base, 2
            while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug, suffix = f"{base}-{suffix}", suffix + 1
            self.slug = slug
        super().save(*args, **kwargs)
    @property
    def primary_image(self):
        return self.images.filter(is_primary=True).first() or self.images.first()
    def __str__(self): return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="products/%Y/%m/", validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])])
    alt_text = models.CharField(max_length=180, blank=True)
    is_primary = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-is_primary", "uploaded_at"]
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.is_primary:
            ProductImage.objects.filter(product=self.product).exclude(pk=self.pk).update(is_primary=False)
        elif not ProductImage.objects.filter(product=self.product, is_primary=True).exists():
            ProductImage.objects.filter(pk=self.pk).update(is_primary=True)
            self.is_primary = True

class SiteSettings(models.Model):
    store_name = models.CharField(max_length=120, default="JERRICO SHOPPING")
    tagline = models.CharField(max_length=180, default="Good finds. Great value.")
    logo = models.ImageField(upload_to="store/", blank=True, validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])])
    whatsapp_number = models.CharField(max_length=24, blank=True, help_text="Include country code")
    facebook_url = models.URLField(blank=True, help_text="Facebook page or profile URL")
    telegram_url = models.URLField(blank=True, help_text="Telegram channel, group, or profile URL")
    business_phone = models.CharField(max_length=24, blank=True)
    contact_email = models.EmailField(blank=True)
    address = models.CharField(max_length=240, blank=True)
    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
    @classmethod
    def load(cls): return cls.objects.get_or_create(pk=1)[0]
    def __str__(self): return self.store_name
