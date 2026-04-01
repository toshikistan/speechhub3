from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='BlogCategory',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=80, unique=True)), ('slug', models.SlugField(blank=True, unique=True))],
        ),
        migrations.CreateModel(
            name='ProductCategory',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=90, unique=True)), ('slug', models.SlugField(blank=True, unique=True))],
        ),
        migrations.CreateModel(
            name='Tag',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=40, unique=True)), ('slug', models.SlugField(blank=True, unique=True))],
        ),
        migrations.CreateModel(
            name='Order',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('total_amount', models.DecimalField(decimal_places=2, default=0, max_digits=10)), ('currency', models.CharField(default='UAH', max_length=3)), ('payment_status', models.CharField(choices=[('created', 'Створено'), ('paid', 'Сплачено')], default='created', max_length=16)), ('buyer', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name='Product',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('title', models.CharField(max_length=180)), ('slug', models.SlugField(blank=True, unique=True)), ('description', models.TextField()), ('price_uah', models.DecimalField(decimal_places=2, max_digits=8)), ('currency', models.CharField(default='UAH', max_length=3)), ('preview', models.ImageField(blank=True, null=True, upload_to='products/previews/')), ('status', models.CharField(choices=[('draft', 'Чернетка'), ('pending', 'На модерації'), ('approved', 'Опубліковано'), ('rejected', 'Відхилено')], default='pending', max_length=10)), ('category', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='core.productcategory')), ('seller', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name='Profile',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('role', models.CharField(choices=[('buyer', 'Покупець'), ('seller', 'Продавець'), ('admin', 'Адмін')], default='buyer', max_length=16)), ('seller_verified', models.BooleanField(default=False)), ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name='ProductImage',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('image', models.ImageField(upload_to='products/gallery/')), ('product', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='images', to='core.product'))],
        ),
        migrations.CreateModel(
            name='ProductFile',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('file', models.FileField(upload_to='products/files/')), ('product', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='files', to='core.product'))],
        ),
        migrations.CreateModel(
            name='Payment',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('provider', models.CharField(choices=[('stripe', 'Stripe'), ('yookassa', 'ЮKassa'), ('manual', 'Ручна')], default='manual', max_length=16)), ('reference', models.CharField(blank=True, max_length=120)), ('receipt', models.ImageField(blank=True, null=True, upload_to='orders/receipts/')), ('order', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to='core.order'))],
        ),
        migrations.CreateModel(
            name='ModerationReport',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('reason', models.TextField()), ('is_resolved', models.BooleanField(default=False)), ('product', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.product')), ('reporter', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name='Cart',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name='BlogPost',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('title', models.CharField(max_length=180)), ('slug', models.SlugField(blank=True, unique=True)), ('lead', models.TextField(blank=True)), ('body', models.TextField(help_text='HTML-контент статті з форматуванням')), ('cover_image', models.ImageField(blank=True, null=True, upload_to='blog/covers/')), ('is_published', models.BooleanField(default=True)), ('meta_title', models.CharField(blank=True, max_length=70)), ('meta_description', models.CharField(blank=True, max_length=160)), ('author', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)), ('category', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='core.blogcategory')), ('tags', models.ManyToManyField(blank=True, to='core.tag'))],
        ),
        migrations.CreateModel(
            name='Review',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('rating', models.PositiveSmallIntegerField(default=5)), ('text', models.TextField(blank=True)), ('author', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)), ('product', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='reviews', to='core.product'))],
        ),
        migrations.CreateModel(
            name='OrderItem',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('price', models.DecimalField(decimal_places=2, max_digits=8)), ('quantity', models.PositiveIntegerField(default=1)), ('order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='core.order')), ('product', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.product'))],
        ),
        migrations.CreateModel(
            name='Comment',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('text', models.TextField()), ('author', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)), ('post', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='comments', to='core.blogpost'))],
        ),
        migrations.CreateModel(
            name='CartItem',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)), ('quantity', models.PositiveIntegerField(default=1)), ('cart', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='core.cart')), ('product', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.product'))],
        ),
    ]
