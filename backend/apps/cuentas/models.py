from django.contrib.auth.models import AbstractUser
from django.db import models

from .managers import UsuarioManager


class Usuario(AbstractUser):
    username = None

    email = models.EmailField("email", unique=True)
    telefono = models.CharField("teléfono", max_length=20, blank=True)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name"]
    objects = UsuarioManager()

    class Meta:
        verbose_name = "usuario"
        verbose_name_plural = "usuarios"

    def __str__(self):
        return self.get_full_name() or self.email
