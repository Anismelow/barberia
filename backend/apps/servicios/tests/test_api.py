import pytest
from django.urls import reverse

from apps.servicios.models import Servicio

URL_LISTA = reverse("servicio-list")


def url_detalle(servicio):
    return reverse("servicio-detail", args=[servicio.id])


@pytest.fixture
def servicio_activo(db):
    return Servicio.objects.create(
        nombre="Corte clásico", duracion_minutos=30, precio="15.00", orden=1
    )


@pytest.fixture
def servicio_inactivo(db):
    return Servicio.objects.create(
        nombre="Diseño de cejas", duracion_minutos=10, precio="5.00", activo=False
    )


def test_anonimo_ve_solo_los_servicios_activos(
    api_client, servicio_activo, servicio_inactivo
):
    respuesta = api_client.get(URL_LISTA)

    assert respuesta.status_code == 200
    nombres = [servicio["nombre"] for servicio in respuesta.json()]
    assert nombres == ["Corte clásico"]


def test_anonimo_no_ve_el_detalle_de_un_servicio_inactivo(
    api_client, servicio_inactivo
):
    respuesta = api_client.get(url_detalle(servicio_inactivo))
    assert respuesta.status_code == 404


def test_personal_ve_tambien_los_servicios_inactivos(
    cliente_personal, servicio_activo, servicio_inactivo
):
    respuesta = cliente_personal.get(URL_LISTA)

    assert respuesta.status_code == 200
    assert len(respuesta.json()) == 2


DATOS_NUEVO_SERVICIO = {
    "nombre": "Mascarilla negra",
    "descripcion": "Limpieza facial",
    "duracion_minutos": 15,
    "precio": "8.50",
}


def test_anonimo_no_puede_crear_un_servicio(api_client, db):
    respuesta = api_client.post(URL_LISTA, DATOS_NUEVO_SERVICIO, format="json")

    assert respuesta.status_code == 403
    assert not Servicio.objects.exists()


def test_personal_puede_crear_un_servicio(cliente_personal):
    respuesta = cliente_personal.post(URL_LISTA, DATOS_NUEVO_SERVICIO, format="json")
    assert respuesta.status_code == 201
    assert Servicio.objects.filter(nombre="Mascarilla negra").exists()


def test_crear_con_duracion_cero_devuelve_400(cliente_personal):
    datos = {**DATOS_NUEVO_SERVICIO, "duracion_minutos": 0}

    respuesta = cliente_personal.post(URL_LISTA, datos, format="json")
    assert respuesta.status_code == 400
    assert respuesta.json()["duracion_minutos"] == [
        "La duración tiene que ser mayor que 0."
    ]
    assert not Servicio.objects.exists()


def test_personal_puede_desactivar_un_servicio(cliente_personal, servicio_activo):
    respuesta = cliente_personal.patch(
        url_detalle(servicio_activo), {"activo": False}, format="json"
    )
    assert respuesta.status_code == 200
    servicio_activo.refresh_from_db()
    assert servicio_activo.activo is False


def test_no_se_puede_borrar_un_servicio(cliente_personal, servicio_activo):
    respuesta = cliente_personal.delete(url_detalle(servicio_activo))

    assert respuesta.status_code == 405
    assert Servicio.objects.filter(id=servicio_activo.id).exists()
