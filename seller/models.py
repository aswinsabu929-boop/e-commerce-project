from django.db import models

# Create your models here.

class Seller(models.Model):
    seller_id=models.AutoField(primary_key=True)
    store_name=models.CharField(max_length=100)
    store_description=models.CharField(max_length=100)
    phone=models.IntegerField()
    email=models.CharField(max_length=50)
    address=models.CharField(max_length=100)
    is_verified=models.BooleanField(default=True)
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)
