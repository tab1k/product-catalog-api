from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.shortcuts import get_object_or_404

from .models import Product, Cart, CartItem
from .serializers import (
    ProductSerializer,
    ProductListSerializer,
    CartSerializer,
    CartItemSerializer,
    AddToCartSerializer,
    UpdateCartItemSerializer
)
from .filters import ProductFilter
from .pagination import ProductPagination


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet для товаров (только чтение)"""
    queryset = Product.objects.all()
    pagination_class = ProductPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price']
    ordering = ['name']
    
    def get_serializer_class(self):
        """Использовать разные сериализаторы для списка и детального просмотра"""
        if self.action == 'list':
            return ProductListSerializer
        return ProductSerializer


class CartViewSet(viewsets.ViewSet):
    """ViewSet для корзины"""
    
    def get_session_id(self, request):
        """Получить session_id из заголовка"""
        session_id = request.headers.get('X-Session-ID')
        if not session_id:
            raise ValueError("X-Session-ID header is required for anonymous users")
        return session_id
    
    def get_cart(self, request):
        """Получить или создать корзину для пользователя или сессии"""
        if request.user.is_authenticated:
            # Для аутентифицированных пользователей
            cart, created = Cart.objects.get_or_create(user=request.user)
            
            # Если есть заголовок X-Session-ID, мигрируем товары из анонимной корзины
            session_id = request.headers.get('X-Session-ID')
            if session_id and created:
                try:
                    anonymous_cart = Cart.objects.get(session_id=session_id, user__isnull=True)
                    # Переносим товары из анонимной корзины
                    for item in anonymous_cart.items.all():
                        CartItem.objects.get_or_create(
                            cart=cart,
                            product=item.product,
                            defaults={'quantity': item.quantity}
                        )
                    anonymous_cart.delete()
                except Cart.DoesNotExist:
                    pass
        else:
            # Для анонимных пользователей
            session_id = self.get_session_id(request)
            cart, created = Cart.objects.get_or_create(session_id=session_id, user__isnull=True)
        
        return cart
    
    def list(self, request):
        """GET /api/cart/ - получить содержимое корзины"""
        try:
            cart = self.get_cart(request)
            serializer = CartSerializer(cart)
            return Response(serializer.data)
        except ValueError as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    def create(self, request):
        """POST /api/cart/ - добавить товар в корзину"""
        try:
            cart = self.get_cart(request)
        except ValueError as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = AddToCartSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        product = get_object_or_404(Product, id=serializer.validated_data['product_id'])
        quantity = serializer.validated_data['quantity']
        
        # Проверить, есть ли уже этот товар в корзине
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity}
        )
        
        if not created:
            # Если товар уже есть, увеличить количество
            cart_item.quantity += quantity
            cart_item.save()
        
        item_serializer = CartItemSerializer(cart_item)
        return Response(item_serializer.data, status=status.HTTP_201_CREATED)
    
    def update(self, request, pk=None):
        """PUT /api/cart/{id}/ - обновить количество товара"""
        try:
            cart = self.get_cart(request)
        except ValueError as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = UpdateCartItemSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        cart_item = get_object_or_404(CartItem, id=pk, cart=cart)
        
        cart_item.quantity = serializer.validated_data['quantity']
        cart_item.save()
        
        item_serializer = CartItemSerializer(cart_item)
        return Response(item_serializer.data)
    
    def destroy(self, request, pk=None):
        """DELETE /api/cart/{id}/ - удалить товар из корзины"""
        try:
            cart = self.get_cart(request)
        except ValueError as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cart_item = get_object_or_404(CartItem, id=pk, cart=cart)
        cart_item.delete()
        
        return Response(status=status.HTTP_204_NO_CONTENT)
