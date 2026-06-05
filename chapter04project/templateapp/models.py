from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.FloatField()
    stores=models.IntegerField()
    compay=models.CharField(max_length=50)
    make_time=models.DateTimeField()
