from django.db import models

class admission(models.Model):

    GENDER_CHOICES=[('male','Male'),('female','Female')]


    name=models.CharField(max_length=50)
    gender=models.CharField(max_length=10,choices=GENDER_CHOICES)
    dob=models.DateField()
    blood_group=models.CharField(max_length=5)
    nationality=models.CharField(max_length=20)
    religion=models.CharField(max_length=20)
    community=models.CharField(max_length=50)
    aadhar=models.IntegerField(max_length=12)

    #contact Details

    mobile=models.IntegerField()
    alt_mobile=models.IntegerField(blank=True,null=True)
    email=models.EmailField()
    permenant_address=models.TextField()
    communication_address=models.TextField(blank=True,null=True)
    
    #Parent/Guardian Details

    father_name=models.CharField(max_length=50)
    father_occupation=models.CharField(max_length=50)
    mother_name=models.CharField(max_length=50)
    mother_occupation=models.CharField(max_length=50)
    parent_contact=models.IntegerField()
    annual_income=models.DecimalField(max_digits=10,decimal_places=2)

    #Academic Details

    tenth_school=models.CharField(max_length=70)
    tenth_board=models.CharField(max_length=70)
    tenth_percentage=models.FloatField()
    tenth_passyear=models.IntegerField()
    twevleth_school=models.CharField(max_length=70)
    twevleth_board=models.CharField(max_length=70)
    twevleth_percentage=models.FloatField()
    medium=models.CharField()


    #course Selection

    course=models.CharField(max_length=100)
    department=models.CharField(max_length=100)

