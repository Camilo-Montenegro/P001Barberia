from django.db import models



class cliente(models.Model):
    cedula = models.CharField(max_length=100)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    fechadenacimiento = models.DateTimeField()
    activo = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created']
    def __str__(self):
        return self.cedula+ " " + self.nombre + " " + self.apellido  


class turnos(models.Model):
    turno= models.CharField(max_length=6, unique=True)
    tipo_de_servicio = models.CharField(
    max_length=50,
    choices=[
        ('corte', 'Corte de cabello'),
        ('barba', 'Barba'),
        ('tinte', 'Tinte de cabello'),
        ('cejas', 'Diseño de cejas'),
        ('combo', 'Corte + Barba'),
    ],
    blank=True)
    fecha_turno = models.DateTimeField()
    cliente = models.ForeignKey(cliente, on_delete=models.RESTRICT)
    activo = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created']
    def __str__(self):
        return self.turno

