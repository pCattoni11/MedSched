from datetime import datetime, timedelta
import pytest

from domain.entities import Paciente, Medico, Consulta
from domain.services.scheduling_service import AgendamentoService
from domain.exceptions import SchedulingError, ValidationError


def test_consulta_nova_intervalo_invalido():
    agora = datetime.utcnow()
    with pytest.raises(ValueError):
        Consulta.nova("p", "m", agora, agora)


def test_agendar_e_colisao():
    svc = AgendamentoService()
    med = Medico.novo("Dr Test", "med@example.com")
    pac = Paciente.novo("Paciente", "p@example.com")
    inicio = datetime.utcnow() + timedelta(hours=1)
    fim = inicio + timedelta(minutes=30)
    svc.disponibilizar_slot(med, inicio, fim)
    c1 = svc.agendar(pac, med, inicio, fim)
    assert c1.medico_id == med.id
    # try to schedule overlapping appointment
    with pytest.raises(SchedulingError):
        svc.agendar(pac, med, inicio, fim)


def test_cancelar_consulta_nao_existe_levanta_validationerror():
    svc = AgendamentoService()
    with pytest.raises(ValidationError):
        svc.cancelar("nao-existe")
