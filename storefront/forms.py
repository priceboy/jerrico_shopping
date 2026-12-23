from django import forms
from catalogue.models import Category, Product, SiteSettings
class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True
class MultipleFileField(forms.FileField):
    widget = MultipleFileInput
    def clean(self, data, initial=None):
        single_clean = super().clean
        if isinstance(data, (list, tuple)):
            return [single_clean(item, initial) for item in data]
        return [single_clean(data, initial)] if data else []
class ProductForm(forms.ModelForm):
    images = MultipleFileField(required=False, help_text="Choose JPG, PNG, or WebP images.")
    class Meta:
        model = Product
        fields = ["name", "description", "price", "category", "subcategory", "availability", "is_featured", "is_published", "is_demo"]
        widgets = {"description": forms.Textarea(attrs={"rows": 5})}
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "parent", "description", "icon", "is_active", "sort_order"]
        widgets = {"description": forms.Textarea(attrs={"rows": 3})}
class SettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = ["store_name", "tagline", "logo", "whatsapp_number", "facebook_url", "telegram_url", "business_phone", "contact_email", "address"]
