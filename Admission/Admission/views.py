from rest_framework import viewsets
from.models import admission
from.serializers import admissionserializers

class admissionviewsets(viewsets.ModelViewSet):
    queryset=admission.objects.all()
    serializer_class=admissionserializers