from rest_framework import serializers
from .models import admission

class admissionserializers(serializers.ModelSerializer):
    class Meta:
        model=admission
        fields='__all__'