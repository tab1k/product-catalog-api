from django.contrib import admin
from .models import Product, Cart, CartItem


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Админ-панель для товаров"""
    list_display = ['id', 'name', 'category', 'price', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['name', 'description']
    ordering = ['name']
    readonly_fields = ['created_at', 'updated_at']


class CartItemInline(admin.TabularInline):
    """Inline для элементов корзины"""
    model = CartItem
    extra = 0
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """Админ-панель для корзин"""
    list_display = ['id', 'session_id', 'created_at', 'get_items_count']
    search_fields = ['session_id']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [CartItemInline]
    
    def get_items_count(self, obj):
        """Получить количество товаров в корзине"""
        return obj.items.count()
    get_items_count.short_description = 'Товаров в корзине'


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    """Админ-панель для элементов корзины"""
    list_display = ['id', 'cart', 'product', 'quantity', 'created_at']
    list_filter = ['created_at']
    search_fields = ['product__name', 'cart__session_id']
    readonly_fields = ['created_at', 'updated_at']
