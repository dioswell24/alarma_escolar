from rest_framework import serializers
from .models import (
    Institucion, Dispositivo, HorarioGeneral, 
    ProgramacionTimbre, ExcepcionHorario, 
    Sensor, RegistroLecturaSensor
)


class InstitucionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Institucion
        fields = '__all__'


class DispositivoSerializer(serializers.ModelSerializer):
    institucion_nombre = serializers.CharField(source='institucion.nombre', read_only=True)
    
    class Meta:
        model = Dispositivo
        fields = '__all__'


class HorarioGeneralSerializer(serializers.ModelSerializer):
    institucion_nombre = serializers.CharField(source='institucion.nombre', read_only=True)
    dia_semana_display = serializers.CharField(source='get_dia_semana_display', read_only=True)
    
    class Meta:
        model = HorarioGeneral
        fields = '__all__'


class ProgramacionTimbreSerializer(serializers.ModelSerializer):
    dispositivo_nombre = serializers.CharField(source='dispositivo.nombre', read_only=True)
    tipo_evento_display = serializers.CharField(source='get_tipo_evento_display', read_only=True)
    
    class Meta:
        model = ProgramacionTimbre
        fields = '__all__'


class ExcepcionHorarioSerializer(serializers.ModelSerializer):
    institucion_nombre = serializers.CharField(source='institucion.nombre', read_only=True)
    
    class Meta:
        model = ExcepcionHorario
        fields = '__all__'


class SensorSerializer(serializers.ModelSerializer):
    dispositivo_nombre = serializers.CharField(source='dispositivo.nombre', read_only=True)
    tipo_sensor_display = serializers.CharField(source='get_tipo_sensor_display', read_only=True)
    estado_display = serializers.CharField(source='get_estado_display', read_only=True)
    
    class Meta:
        model = Sensor
        fields = '__all__'


class RegistroLecturaSensorSerializer(serializers.ModelSerializer):
    sensor_nombre = serializers.CharField(source='sensor.nombre', read_only=True)
    
    class Meta:
        model = RegistroLecturaSensor
        fields = '__all__'