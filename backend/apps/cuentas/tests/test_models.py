import pytest
from django.db import IntegrityError

from apps.cuentas.models import Usuario


def test_str_sin_nombre_devuelve_el_email():
    usuario = Usuario(email="ana@test.com")

    resultado = str(usuario)

    assert resultado == "ana@test.com"


def test_str_con_nombre_devuelve_el_nombre_completo():
    usuario = Usuario(
        email="anyell@test.com", first_name="anyell", last_name="mendoza lopez"
    )

    resultado = str(usuario)

    assert resultado == "anyell mendoza lopez"


@pytest.mark.django_db
def test_no_puede_haber_dos_usuarios_con_el_mismo_email():
    Usuario.objects.create_user(email="ana@test.com", password="Clave-123")

    with pytest.raises(IntegrityError):
        Usuario.objects.create_user(email="ana@test.com", password="Otra-456")
