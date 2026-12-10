import pytest
from rest_framework.test import APIClient

from apps.cuentas.models import Usuario


@pytest.fixture
def api_client():
    """Cliente de la API sin login (un visitante anónimo)."""
    return APIClient()


@pytest.fixture
def usuario_personal(db):
    """Usuario del personal de la barbería (is_staff=True)."""
    return Usuario.objects.create_user(
        email="personal@test.com",
        password="Clave-123",
        first_name="Personal",
        is_staff=True,
    )


@pytest.fixture
def cliente_personal(usuario_personal):
    """Cliente de la API con la sesión del personal iniciada."""
    cliente = APIClient()
    cliente.force_authenticate(user=usuario_personal)
    return cliente
