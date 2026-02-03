from django.db import models

class Product(models.Model):
    abstract = True
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()
    stock = models.IntegerField()
    image_url = models.CharField(max_length=2083)

class Offer(models.Model):
    code = models.CharField(max_length=10, unique=True)
    description = models.CharField(max_length=255)
    discount = models.FloatField()
