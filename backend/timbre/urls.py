from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    InstitucionViewSet, DispositivoViewSet, 
    HorarioGeneralViewSet, ProgramacionTimbreViewSet,
    ExcepcionHorarioViewSet, SensorViewSet,
    RegistroLecturaSensorViewSet
)

app_name = 'timbre'

router = DefaultRouter()
router.register(r'instituciones', InstitucionViewSet)
router.register(r'dispositivos', DispositivoViewSet)
router.register(r'horarios', HorarioGeneralViewSet)
router.register(r'programaciones', ProgramacionTimbreViewSet)
router.register(r'excepciones', ExcepcionHorarioViewSet)
router.register(r'sensores', SensorViewSet)
router.register(r'lecturas', RegistroLecturaSensorViewSet)

urlpatterns = [
    path('', include(router.urls)),
]