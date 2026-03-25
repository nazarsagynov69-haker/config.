from django.contrib.auth.views import LoginView
from django.urls import path, include
from .views import *
from rest_framework import routers


router = routers.SimpleRouter()
router.register('users', UserProfileViewSet, basename='users')
router.register('category', CategoryViewSet, basename='category')
router.register('subcategory', SubCategoryViewSet, basename='SubCategory')
router.register('review', ReviewViewSet, basename='Review')
router.register('product', ProductViewSet, basename='product')
router.register('product_images', ProductImagesViewSet, basename='product_images')
router.register('basket', BasketViewSet, basename='basket')
router.register('basketitem', BasketItemViewSet, basename='basketitem')
router.register('Favorite',FavoriteViewSet, basename='Favorite')
router.register('FavoriteItem',FavoriteItemViewSet, basename='FavoriteItem')





urlpatterns = [
    path('', include(router.urls)),
    path('auth/register/',RegisterView.as_view(), name='register'),
    path('auth/login/', CustomLoginView.as_view(), name='login'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    path('auth/user/',UserProfileViewSet.as_view({'get': 'list'}), name='user'),
]