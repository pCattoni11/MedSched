from datetime import datetime, timedelta
import pytest

from domain.entities import Agenda, SlotAgenda


def test_adicionar_e_encontrar_slot():
    a = Agenda(medico_id="m1")
    inicio = datetime.utcnow()
    fim = inicio + timedelta(minutes=30)
    a.adicionar_slot(inicio, fim)
    slots = a.slots()
    assert len(slots) == 1
    found = a.encontrar_slot_disponivel(inicio, fim)
    assert found is not None


def test_adicionar_slot_sobreposto_levanta_erro():
    a = Agenda(medico_id="m1")
    inicio = datetime.utcnow()
    meio = inicio + timedelta(minutes=15)
    fim = inicio + timedelta(minutes=30)
    a.adicionar_slot(inicio, fim)
    with pytest.raises(ValueError):
        a.adicionar_slot(meio, meio + timedelta(minutes=30))


def test_bloquear_desbloquear():
    a = Agenda(medico_id="m1")
    inicio = datetime.utcnow()
    fim = inicio + timedelta(minutes=30)
    a.bloquear(inicio, fim)
    slots = a.slots()
    assert any(s.bloqueado for s in slots)
    a.desbloquear(inicio, fim)
    slots = a.slots()
    assert not any(s.bloqueado for s in slots)
