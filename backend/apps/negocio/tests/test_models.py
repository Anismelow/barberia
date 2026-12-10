from datetime import date

import pytest
from django.db import IntegrityError

from apps.negocio.models import CierreLocal, ConfiguracionNegocio


@pytest.fixture
def cierre_navidad(db):
    return CierreLocal.objects.create(
        motivo="Navidad", fecha_inicio=date(2026, 12, 24), fecha_fin=date(2026, 12, 26)
    )


@pytest.mark.django_db
def test_obtener_crea_la_configuracion_si_no_existe():
    configuracion = ConfiguracionNegocio.obtener()

    assert configuracion.pk == 1
    assert ConfiguracionNegocio.objects.count() == 1
