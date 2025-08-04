from rest_framework import viewsets
from .models import Form
from .serializers import Formserializer

class Formviewset(viewsets.ModelViewSet):
    queryset=Form.objects.all()
    serializer_class=Formserializer