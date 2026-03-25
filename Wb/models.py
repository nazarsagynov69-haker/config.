from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
import uuid
class UserProfile (AbstractUser):
    CHOICES_ROLE = (
    ('admin', 'admin'),
    ('client', 'client'),
    )
    role = models.CharField(choices=CHOICES_ROLE,default='client')
    phone_number = PhoneNumberField()

    def __str__(self):
        return f'{self.first_name}-{self.last_name}'


class Category (models.Model):
    category_name = models.CharField(max_length=50,unique=True)
    category_icon = models.ImageField(upload_to='category_icon/')
    created_date = models.DateTimeField(auto_now_add=True,)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.category_name

class Subcategory (models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE)




class Product(models.Model):
    Subcategory = models.ForeignKey(Subcategory,on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    article_number = models.CharField(max_length=20, unique=True, blank=True)
    product_name = models.CharField(max_length=50)
    product_price = models.PositiveIntegerField()
    product_description = models.TextField()
    product_quentity = models.PositiveIntegerField(default=1)
    product_created = models.DateTimeField(auto_now_add=True)
    product_update = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name


    def save(self, *args, **kwargs):
        if not self.article_number:
            self.article_number = self.generate_article_number()
        super().save(*args, **kwargs)

    def generate_article_number(self):
        return str(uuid.uuid4())[:8].upper()



class ProductImages(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    product_images = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return self.product.product_name


class Review (models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    description = models.TextField()
    rating = models.CharField(choices=[(i,str(i))for i in range(1,6)], default='0')
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product.product_name



class Favorite (models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date  = models.DateTimeField(auto_now=True)
    def str(self):
        return self.user.username


class Basket (models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date  = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.user.username


class FavoriteItem (models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    def str(self):
        return self.product.product_name


class BasketItem (models.Model):
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    def str(self):
        return self.product.product_name


# Create your models here.
