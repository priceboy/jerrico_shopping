from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("catalogue", "0003_product_demo_image_product_is_demo")]

    operations = [
        migrations.AddField(
            model_name="sitesettings",
            name="facebook_url",
            field=models.URLField(blank=True, help_text="Facebook page or profile URL"),
        ),
        migrations.AddField(
            model_name="sitesettings",
            name="telegram_url",
            field=models.URLField(blank=True, help_text="Telegram channel, group, or profile URL"),
        ),
    ]
