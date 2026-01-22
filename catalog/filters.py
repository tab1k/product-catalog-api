from django.db import models
from django_filters import rest_framework as filters
from .models import Product


class ProductFilter(filters.FilterSet):
    """Фильтр для товаров"""
    category = filters.CharFilter(field_name='category', lookup_expr='iexact')
    min_price = filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = filters.NumberFilter(field_name='price', lookup_expr='lte')
    search = filters.CharFilter(method='filter_search')
    
    class Meta:
        model = Product
        fields = ['category', 'min_price', 'max_price', 'search']
    
    def filter_search(self, queryset, name, value):
        """Поиск по названию и описанию"""
        return queryset.filter(
            models.Q(name__icontains=value) | models.Q(description__icontains=value)
        )
