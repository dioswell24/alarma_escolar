cd backend
python manage.py createsuperuserfrom django.db import models

# Create your models here.

class Institucion(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(max_length=100, blank=True, null=True)
    horario_default = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'Institucion'


class Dispositivo(models.Model):
    TIPO_CONEXION = [
        ('wifi', 'WiFi'),
        ('ethernet', 'Ethernet'),
        ('gpio', 'GPIO'),
    ]
    ESTADO = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('mantenimiento', 'Mantenimiento'),
    ]

    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=100, blank=True, null=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CONEXION)
    institucion = models.ForeignKey(Institucion, on_delete=models.CASCADE, related_name='dispositivos')
    estado = models.CharField(max_length=20, choices=ESTADO, default='activo')

    def __str__(self):
        return f"{self.nombre} - {self.institucion.nombre}"

    class Meta:
        db_table = 'Dispositivo'


class HorarioGeneral(models.Model):
    DIA_SEMANA = [
        (1, 'Lunes'),
        (2, 'Martes'),
        (3, 'Miércoles'),
        (4, 'Jueves'),
        (5, 'Viernes'),
        (6, 'Sábado'),
        (7, 'Domingo'),
    ]
    TIPO_JORNADA = [
        ('mañana', 'Mañana'),
        ('tarde', 'Tarde'),
    ]

    institucion = models.ForeignKey(Institucion, on_delete=models.CASCADE, related_name='horarios')
    dia_semana = models.IntegerField(choices=DIA_SEMANA)
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    tipo_jornada = models.CharField(max_length=20, choices=TIPO_JORNADA)

    def __str__(self):
        return f"{self.get_dia_semana_display()} - {self.institucion.nombre}"

    class Meta:
        db_table = 'HorarioGeneral'
        ordering = ['dia_semana', 'hora_inicio']


class ProgramacionTimbre(models.Model):
    TIPO_EVENTO = [
        ('inicio', 'Inicio de clase'),
        ('recreo', 'Recreo'),
        ('fin_recreo', 'Fin de recreo'),
        ('salida', 'Salida'),
        ('personalizado', 'Personalizado'),
    ]

    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE, related_name='programaciones')
    horario = models.ForeignKey(HorarioGeneral, on_delete=models.CASCADE, related_name='programaciones')
    hora_evento = models.TimeField()
    tipo_evento = models.CharField(max_length=30, choices=TIPO_EVENTO)
    descripcion = models.CharField(max_length=200, blank=True, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.hora_evento} - {self.tipo_evento} - {self.dispositivo.nombre}"

    class Meta:
        db_table = 'ProgramacionTimbre'
        ordering = ['hora_evento']


class ExcepcionHorario(models.Model):
    institucion = models.ForeignKey(Institucion, on_delete=models.CASCADE, related_name='excepciones')
    fecha = models.DateField()
    nuevo_inicio = models.TimeField(blank=True, null=True)
    nuevo_fin = models.TimeField(blank=True, null=True)
    timbres_desactivados = models.BooleanField(default=False)
    motivo = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.fecha} - {self.motivo}"

    class Meta:
        db_table = 'ExcepcionHorario'
        ordering = ['fecha']


class Sensor(models.Model):
    TIPO_SENSOR = [
        ('movimiento', 'Movimiento'),
        ('temperatura', 'Temperatura'),
        ('boton', 'Botón'),
        ('rele', 'Relé'),
        ('sonido', 'Sonido'),
    ]
    ESTADO_SENSOR = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('mantenimiento', 'Mantenimiento'),
    ]

    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE, related_name='sensores')
    nombre = models.CharField(max_length=50)
    tipo_sensor = models.CharField(max_length=30, choices=TIPO_SENSOR)
    puerto_conexion = models.CharField(max_length=10, blank=True, null=True)
    unidad_medida = models.CharField(max_length=20, blank=True, null=True)
    umbral_alarma = models.CharField(max_length=20, blank=True, null=True)
    estado = models.CharField(max_length=20, choices=ESTADO_SENSOR, default='activo')
    ultima_lectura = models.CharField(max_length=50, blank=True, null=True)
    ultima_actualizacion = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} ({self.get_tipo_sensor_display()})"

    class Meta:
        db_table = 'Sensor'


class RegistroLecturaSensor(models.Model):
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, related_name='lecturas')
    valor_lectura = models.CharField(max_length=50)
    timestamp_lectura = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sensor.nombre} - {self.valor_lectura}"

    class Meta:
        db_table = 'RegistroLecturaSensor'
        ordering = ['-timestamp_lectura']
