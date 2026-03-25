from django.contrib import admin
from .models import *

admin.site.register(UserProfile)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductImages)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)
admin.site.register(Basket)
admin.site.register(BasketItem)
# Register your models here.
