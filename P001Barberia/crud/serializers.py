from rest_framework import serializers
from .models import cliente,turnos

class ClienteSerializer(serializers.ModelSerializer):  
    class Meta:
        model = cliente
        fields = '__all__'
        read_only_fields = ('created',)

class turnosSerializer(serializers.ModelSerializer):  
    class Meta:
        model = turnos
        fields = '__all__'
        read_only_fields = ('created',)


