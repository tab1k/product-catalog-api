from rest_framework import serializers
from .models import Product, Cart, CartItem


class ProductSerializer(serializers.ModelSerializer):
    """Сериализатор для детального просмотра товара"""
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'image', 'category', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class ProductListSerializer(serializers.ModelSerializer):
    """Сериализатор для списка товаров (упрощенный)"""
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'image', 'category']


class CartItemSerializer(serializers.ModelSerializer):
    """Сериализатор для элемента корзины"""
    product = ProductSerializer(read_only=True)
    total_price = serializers.SerializerMethodField()
    
    class Meta:
        model = CartItem
        fields = ['id', 'product', 'quantity', 'total_price', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
    
    def get_total_price(self, obj):
        """Получить общую стоимость позиции"""
        return obj.get_total_price()


class CartSerializer(serializers.ModelSerializer):
    """Сериализатор для корзины"""
    items = CartItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    total_items = serializers.SerializerMethodField()
    
    class Meta:
        model = Cart
        fields = ['id', 'session_id', 'items', 'total_price', 'total_items', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
    
    def get_total_price(self, obj):
        """Получить общую стоимость корзины"""
        return obj.get_total_price()
    
    def get_total_items(self, obj):
        """Получить общее количество товаров"""
        return obj.get_total_items()


class AddToCartSerializer(serializers.Serializer):
    """Сериализатор для добавления товара в корзину"""
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1, default=1)
    
    def validate_product_id(self, value):
        """Проверить существование товара"""
        if not Product.objects.filter(id=value).exists():
            raise serializers.ValidationError("Товар с таким ID не существует")
        return value


class UpdateCartItemSerializer(serializers.Serializer):
    """Сериализатор для обновления количества товара в корзине"""
    quantity = serializers.IntegerField(min_value=1)
