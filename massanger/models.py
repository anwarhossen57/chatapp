from django.db import models

# Create your models here.

class Cars(models.Model):

    brand = models.CharField(max_length=30)
    model = models.CharField(max_length=50)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.brand} {self.model} {self.year}"