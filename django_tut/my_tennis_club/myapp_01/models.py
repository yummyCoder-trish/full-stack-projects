from django.db import models

# Create your models here.

class ClubUserModel(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField(2)
    address = models.CharField(max_length=30)
    date =models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='photos/')

    def __str__(self):
        return self.name