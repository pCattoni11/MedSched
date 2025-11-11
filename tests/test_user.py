from datetime import datetime
import pytest

from domain.entities import Paciente, Medico, Usuario
from domain.enum import Perfil


def test_paciente_novo_sets_fields_and_normalizes_email():
    p = Paciente.novo(" João ", "TEST@EXAMPLE.COM ", telefone="  ")
    assert p.nome == "João"
    assert p.email == "test@example.com"
    assert p.perfil == Perfil.PACIENTE
    assert p.telefone is None


def test_usuario_nome_setter_validation():
    p = Paciente.novo("Nome Valido", "a@b.com")
    with pytest.raises(ValueError):
        p.nome = "  x "