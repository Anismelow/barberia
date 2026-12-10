import pytest

from apps.cuentas.models import Usuario


@pytest.mark.django_db
def test_create_user_normaliza_el_dominio_del_email():
    usuario = Usuario.objects.create_user(email="Ana@GMAIL.com", password="Clave-123")

    assert usuario.email == "Ana@gmail.com"


@pytest.mark.django_db
def test_create_user_guarda_la_contrasena_cifrada():
    usuario = Usuario.objects.create_user(email="ana@test.com", password="Clave-123")

    assert usuario.password != "Clave-123"
    assert usuario.check_password("Clave-123")


@pytest.mark.django_db
def test_create_user_no_es_staff_ni_superusuario():
    usuario = Usuario.objects.create_user(email="ana@test.com", password="Clave-123")

    assert usuario.is_staff is False
    assert usuario.is_superuser is False


def test_create_user_sin_email_lanza_error():
    with pytest.raises(ValueError, match="email es obligatorio"):
        Usuario.objects.create_user(email="", password="Clave-123")


@pytest.mark.django_db
def test_create_superuser_es_staff_y_superusuario():
    usuario = Usuario.objects.create_superuser(
        email="jefe@test.com", password="Clave-123"
    )

    assert usuario.is_staff is True
    assert usuario.is_superuser is True


def test_create_superuser_sin_is_staff_lanza_error():
    with pytest.raises(ValueError, match="is_staff=True"):
        Usuario.objects.create_superuser(
            email="jefe@test.com", password="Clave-123", is_staff=False
        )
