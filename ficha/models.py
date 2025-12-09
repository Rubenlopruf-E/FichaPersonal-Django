from django.db import models

# Create your models here.
class Curso(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Mascota(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Ficha(models.Model):
    apellidos = models.CharField(max_length=100)
    nombre = models.CharField(max_length=100)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    letra_o_especialidad = models.CharField(max_length=50, blank=True, null=True)
    SEXO_CHOICES = [
        ('H', 'Hombre'),
        ('M', 'Mujer'),
        ('O', 'Otro'),
    ]
    
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    fecha_nacimiento = models.DateField()
    pasaporte = models.CharField(max_length=50)
    direccion = models.CharField(max_length=255)
    telefono_privado = models.CharField(max_length=20)
    movil = models.CharField(max_length=20, blank=True, null=True)
    email_alumno = models.EmailField()
    email_padres = models.EmailField()
    profesion_padre = models.CharField(max_length=100, blank=True, null=True)
    profesion_madre = models.CharField(max_length=100, blank=True, null=True)
    edad_hermanos = models.CharField(max_length=50, blank=True, null=True)
    edad_hermanas = models.CharField(max_length=50, blank=True, null=True)
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE, blank=True, null=True)
    otra_mascota = models.CharField(max_length=100, blank=True, null=True)
    problemas_salud = models.TextField(blank=True, null=True)
    vegetariano = models.BooleanField(default=False)
    PREFERENCIA_INTERCAMBIO = [
        ('CHICO', 'Prefiere chico'),
        ('CHICA', 'Prefiere chica'),
        ('NINGUNO', 'Da igual'),
    ]
    preferencia_intercambio = models.CharField(max_length=10, choices=PREFERENCIA_INTERCAMBIO)
    puedo_alojar_dos = models.BooleanField(default=False)
    larga_duracion = models.BooleanField(default=False)
    foto = models.ImageField(upload_to='fotos/', blank=True, null=True)

    def __str__(self):
        return f'{self.apellidos}, {self.nombre} ({self.curso}-{self.curso_especifico})'