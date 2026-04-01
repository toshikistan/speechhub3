from django.contrib import admin

from .models import (
    BlogCategory,
    BlogPost,
    Cart,
    CartItem,
    Comment,
    ModerationReport,
    Order,
    OrderItem,
    Payment,
    Product,
    ProductCategory,
    ProductFile,
    ProductImage,
    Profile,
    Review,
    Tag,
)

admin.site.site_header = 'SpeechHub Адміністрування'
admin.site.site_title = 'SpeechHub Admin'
admin.site.index_title = 'Панель керування'


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'seller_verified', 'updated_at')
    list_filter = ('role', 'seller_verified')
    search_fields = ('user__username', 'user__email')


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'is_published', 'updated_at')
    list_filter = ('is_published', 'category', 'created_at')
    search_fields = ('title', 'lead', 'body', 'meta_title', 'meta_description')
    prepopulated_fields = {'slug': ('title',)}


admin.site.register(Comment)


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}


class ProductFileInline(admin.TabularInline):
    model = ProductFile
    extra = 1


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'seller', 'category', 'price_uah', 'currency', 'status', 'updated_at')
    list_filter = ('status', 'currency', 'category', 'created_at')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    inlines = (ProductFileInline, ProductImageInline)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'buyer', 'total_amount', 'currency', 'payment_status', 'created_at')
    list_filter = ('payment_status', 'currency', 'created_at')
    search_fields = ('buyer__username',)


admin.site.register(OrderItem)
admin.site.register(Payment)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Review)
admin.site.register(ModerationReport)
