from django.db import models
from app.models import *

class studentmodel(models.Model):
    name=models.CharField(max_length=100)
    roll=models.IntegerField(max_length=100,null=True)
    dep=models.CharField(max_length=100)
    dob=models.DateField(null=True)
    detais=models.TextField(null=True)
