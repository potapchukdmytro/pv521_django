from django.db import models

# Create your models here.
class Genre(models.Model):
    name = models.CharField(max_length=25)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True) # blank=True не обов'язкове поле
    price = models.DecimalField(max_digits=10, decimal_places=2)
    language = models.CharField(max_length=50)
    play_time = models.CharField(max_length=50)
    players = models.CharField(max_length=50)
    image = models.CharField(max_length=255, blank=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0)

    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name='products')

    def __str__(self):
        return self.name