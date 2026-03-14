from django.db import models

# Create your models here.
class Students(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    mobile = models.CharField(max_length=20)
    nid = models.CharField(max_length=20)

class Employees(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    mobile = models.CharField(max_length=20)
    designation = models.CharField(max_length=50)