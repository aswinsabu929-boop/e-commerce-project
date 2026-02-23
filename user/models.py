from django.db import models
from core.models import Product

# Create your models here.

class Buyer(models.Model):
    buyer_id=models.AutoField(primary_key=True)
    full_name=models.CharField(max_length=100)
    phone=models.IntegerField()
    address=models.CharField(max_length=50)
    profilleImage=models.ImageField(upload_to='Buyer')
    dob=models.DateField()


class Cart(models.Model):
    buyer_id = models.ForeignKey(Buyer, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)


class Cart_item(models.Model):
    cart_id = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField()


class Wishlist(models.Model):
    buyer_id = models.ForeignKey(Buyer, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at  = models.DateTimeField(auto_now_add=True)



class Order(models.Model):
    buyer_id = models.ForeignKey(Buyer, on_delete=models.CASCADE)
    total_amount = models.DecimalField()
    status = models.CharField(max_length=100)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField()

class Payment(models.Model):
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=100)
    payment_status = models.CharField(max_length=100)
    transaction_id = models.ForeignKey(Order, on_delete=models.CASCADE)
    paid_amount = models.DecimalField()
    paid_at = models.DateTimeField(auto_now_add=True)

class Review(models.Model):
    user_id = models.ForeignKey(Buyer, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    rating = models.CharField(max_length=100)
    review_text = models.TextField()
    created_at  = models.DateTimeField(auto_now_add=True)

class Comment(models.Model):
    buyer_id = models.ForeignKey(Buyer, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    comment_text = models.TextField()
    created_at  = models.DateTimeField(auto_now_add=True)



