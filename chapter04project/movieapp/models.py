from django.db import models

# Create your models here.
class Movie(models.Model):
    name=models.CharField(max_length=100)
    director=models.CharField(max_length=50)
    actors=models.CharField(max_length=100)
    publish_date=models.DateField()
    period=models.IntegerField()
    rates=models.FloatField()
