import django_filters
from .models import Product

class ProductFilter(django_filters.FilterSet):
    class Meta:
        model = Product
        fields = {
            'product_name':['exact'],
            'product_price':['lt', 'gt'],
            'product_created': ['lt', 'gt'],
            'product_update': ['gt', 'lt']
        }