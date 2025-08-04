from django.db import models

class attendance(models.Model):  # Capitalized class name is recommended
    name = models.CharField(max_length=50)
    roll = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()

    status_choice = [
        ('present', 'Present'),
        ('absent', 'Absent'),
    ]

    status = models.CharField(max_length=7, choices=status_choice, default='absent')


