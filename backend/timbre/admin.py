from django.contrib import admin
from .models import (
    Institucion, Dispositivo, HorarioGeneral, 
    ProgramacionTimbre, ExcepcionHorario, 
    Sensor, RegistroLecturaSensor
)

@admin.register(Institucion)
class InstitucionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'direccion', 'telefono', 'email')
    search_fields = ('nombre',)


@admin.register(Dispositivo)
class DispositivoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'ubicacion', 'tipo', 'institucion', 'estado')
    list_filter = ('estado', 'tipo', 'institucion')
    search_fields = ('nombre', 'ubicacion')


@admin.register(HorarioGeneral)
class HorarioGeneralAdmin(admin.ModelAdmin):
    list_display = ('institucion', 'dia_semana', 'hora_inicio', 'hora_fin', 'tipo_jornada')
    list_filter = ('institucion', 'dia_semana', 'tipo_jornada')


@admin.register(ProgramacionTimbre)
class ProgramacionTimbreAdmin(admin.ModelAdmin):
    list_display = ('dispositivo', 'hora_evento', 'tipo_evento', 'descripcion', 'activo')
    list_filter = ('activo', 'tipo_evento', 'dispositivo')
    search_fields = ('descripcion',)


@admin.register(ExcepcionHorario)
class ExcepcionHorarioAdmin(admin.ModelAdmin):
    list_display = ('institucion', 'fecha', 'nuevo_inicio', 'nuevo_fin', 'timbres_desactivados', 'motivo')
    list_filter = ('institucion', 'fecha')
    search_fields = ('motivo',)


@admin.register(Sensor)
class SensorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'dispositivo', 'tipo_sensor', 'puerto_conexion', 'estado')
    list_filter = ('estado', 'tipo_sensor', 'dispositivo')
    search_fields = ('nombre',)


@admin.register(RegistroLecturaSensor)
class RegistroLecturaSensorAdmin(admin.ModelAdmin):
    list_display = ('sensor', 'valor_lectura', 'timestamp_lectura')
    list_filter = ('sensor', 'timestamp_lectura')
