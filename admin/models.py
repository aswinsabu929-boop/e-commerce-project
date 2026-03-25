from django.db import models

# Create your models here.

class Admin(models.Model):
    user_id=models.AutoField(primary_key=True)
    admin_name=models.CharField(max_length=100)
    phone=models.IntegerField()
    profile_image=models.ImageField(upload_to='admin/')
    permissions=models.BooleanField()