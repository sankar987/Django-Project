from django.db import models

class Form(models.Model):
    fullname=models.CharField(max_length=50)
    fathername=models.CharField(max_length=50)
    dob=models.DateField()
    phone=models.IntegerField()
    file=models.FileField()