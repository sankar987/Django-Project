from rest_framework import viewsets
from .models import attendance
from .serializers import attendanceserializer

class attendanceviewset(viewsets.ModelViewSet):
    queryset=attendance.objects.all()
    serializer_class=attendanceserializer