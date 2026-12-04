from django.conf import settings
from django.db import models


class Post(models.Model):
  titulo = models.CharField(max_length=200)
  imagen = models.ImageField(upload_to='posts/', blank=True, null=True)
  contenido = models.TextField()
  fecha_creacion = models.DateTimeField(auto_now_add=True)
  autor = models.ForeignKey(
      settings.AUTH_USER_MODEL, on_delete=models.CASCADE
  )

  def __str__(self):
    return self.titulo
