from urllib.parse import quote
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from catalogue.models import Category, Product, ProductImage, SiteSettings
from .forms import CategoryForm, ProductForm, SettingsForm
def public_products():
    return Product.objects.filter(is_published=True, category__is_active=True).select_related("category", "subcategory").prefetch_related("images")
def home(request):
    products = public_products()
    return render(request, "storefront/home.html", {"featured_products": products.filter(is_featured=True)[:4], "recent_products": products[:8], "discovery_products": products.order_by("?")[:4], "categories": Category.objects.filter(parent__isnull=True, is_active=True).prefetch_related("children")})
def product_list(request):
    qs = public_products()
    query = request.GET.get("q", "").strip()
    if query: qs = qs.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(category__name__icontains=query) | Q(subcategory__name__icontains=query)).distinct()
    page = Paginator(qs, 12).get_page(request.GET.get("page"))
    return render(request, "storefront/product_list.html", {"page": page, "products": page.object_list, "query": query})
def category_detail(request, slug):
    category = get_object_or_404(Category.objects.prefetch_related("children"), slug=slug, is_active=True)
    ids = [category.pk, *category.children.filter(is_active=True).values_list("pk", flat=True)]
    products = public_products().filter(Q(category_id__in=ids) | Q(subcategory_id__in=ids)).distinct()
    page = Paginator(products, 12).get_page(request.GET.get("page"))
    return render(request, "storefront/product_list.html", {"page": page, "products": page.object_list, "category": category})
def product_detail(request, slug):
    product = get_object_or_404(public_products(), slug=slug)
    number = "".join(c for c in SiteSettings.load().whatsapp_number if c.isdigit())
    message = f"Hello, I am interested in the {product.name} listed on JERRICO SHOPPING. Is it still available? Ref: {request.build_absolute_uri()}"
    return render(request, "storefront/product_detail.html", {"product": product, "whatsapp_url": f"https://wa.me/{number}?text={quote(message)}" if number else ""})
@login_required
def dashboard(request):
    products = Product.objects.select_related("category").order_by("-created_at")
    return render(request, "storefront/dashboard.html", {"product_count": Product.objects.count(), "category_count": Category.objects.count(), "available_count": Product.objects.filter(availability="available").count(), "recent_products": products[:6]})
@login_required
def manage_products(request):
    return render(request, "storefront/manage_products.html", {"products": Product.objects.select_related("category").prefetch_related("images")})
@login_required
def product_edit(request, pk=None):
    instance = get_object_or_404(Product, pk=pk) if pk else None
    form = ProductForm(request.POST or None, request.FILES or None, instance=instance)
    if request.method == "POST" and form.is_valid():
        product = form.save()
        if not product.is_demo and product.demo_image:
            product.demo_image = ""
            product.save(update_fields=["demo_image"])
        for image in request.FILES.getlist("images"):
            ProductImage.objects.create(product=product, image=image, is_primary=not product.images.filter(is_primary=True).exists())
        messages.success(request, "Product saved.")
        return redirect("manage_products")
    return render(request, "storefront/product_form.html", {"form": form, "product": instance})
@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        messages.success(request, "Product deleted.")
        return redirect("manage_products")
    return render(request, "storefront/confirm_delete.html", {"object": product, "kind": "product"})
@login_required
def image_delete(request, pk):
    image = get_object_or_404(ProductImage, pk=pk)
    product_pk = image.product_id
    if request.method == "POST": image.delete()
    return redirect("product_edit", pk=product_pk)

@login_required
def image_primary(request, pk):
    image = get_object_or_404(ProductImage, pk=pk)
    product_pk = image.product_id
    if request.method == "POST":
        image.is_primary = True
        image.save()
        messages.success(request, "Primary photo updated.")
    return redirect("product_edit", pk=product_pk)
@login_required
def manage_categories(request):
    return render(request, "storefront/manage_categories.html", {"categories": Category.objects.filter(parent__isnull=True).prefetch_related("children")})
@login_required
def category_edit(request, pk=None):
    instance = get_object_or_404(Category, pk=pk) if pk else None
    form = CategoryForm(request.POST or None, instance=instance)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Category saved.")
        return redirect("manage_categories")
    return render(request, "storefront/category_form.html", {"form": form, "category": instance})
@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        try:
            category.delete()
            messages.success(request, "Category deleted.")
            return redirect("manage_categories")
        except Exception:
            messages.error(request, "This category contains products. Move or delete them before removing it.")
            return redirect("manage_categories")
    return render(request, "storefront/confirm_delete.html", {"object": category, "kind": "category"})
@login_required
def settings_edit(request):
    instance = SiteSettings.load()
    form = SettingsForm(request.POST or None, request.FILES or None, instance=instance)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Store settings updated.")
        return redirect("settings_edit")
    return render(request, "storefront/settings_form.html", {"form": form})
