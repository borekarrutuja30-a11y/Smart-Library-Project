from django.db import models

# Create your models here.
class student (models.Model):
    roll=models.IntegerField(unique=True)
    name=models.CharField(max_length=20)
    email=models.EmailField(unique=True)

class Book (models.Model):
    title=models.CharField(max_length=30)
    author=models.CharField(max_length=50)
    available_copies=models.PositiveIntegerField(default=1)