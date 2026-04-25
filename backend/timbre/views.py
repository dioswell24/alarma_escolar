from rest_framework import viewsets
from rest_framework import permissions
from .models import (
    Institucion, Dispositivo, HorarioGeneral, 
    ProgramacionTimbre, ExcepcionHorario, 
    Sensor, RegistroLecturaSensor
)
from .serializers import (
    InstitucionSerializer, DispositivoSerializer, 
    HorarioGeneralSerializer, ProgramacionTimbreSerializer,
    ExcepcionHorarioSerializer, SensorSerializer,
    RegistroLecturaSensorSerializer
)


class InstitucionViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Institucion"""
    queryset = Institucion.objects.all()
    serializer_class = InstitucionSerializer
    permission_classes = [permissions.AllowAny]


class DispositivoViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Dispositivo"""
    queryset = Dispositivo.objects.all()
    serializer_class = DispositivoSerializer
    permission_classes = [permissions.AllowAny]


class HorarioGeneralViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo HorarioGeneral"""
    queryset = HorarioGeneral.objects.all()
    serializer_class = HorarioGeneralSerializer
    permission_classes = [permissions.AllowAny]


class ProgramacionTimbreViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo ProgramacionTimbre"""
    queryset = ProgramacionTimbre.objects.all()
    serializer_class = ProgramacionTimbreSerializer
    permission_classes = [permissions.AllowAny]


class ExcepcionHorarioViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo ExcepcionHorario"""
    queryset = ExcepcionHorario.objects.all()
    serializer_class = ExcepcionHorarioSerializer
    permission_classes = [permissions.AllowAny]


class SensorViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Sensor"""
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer
    permission_classes = [permissions.AllowAny]


class RegistroLecturaSensorViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo RegistroLecturaSensor"""
    queryset = RegistroLecturaSensor.objects.all()
    serializer_class = RegistroLecturaSensorSerializer
    permission_classes = [permissions.AllowAny]
