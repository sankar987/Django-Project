from rest_framework import serializers
from .models import attendance

class attendanceserializer(serializers.ModelSerializer):
    class Meta:
        model=attendance
        fields=['name','roll','date','time','status']