from .models import Category, Product
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)



@register(Product)
class ProductCategoryTranslationOptions(TranslationOptions):
    fields = ('product_name','product_description')