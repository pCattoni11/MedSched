"""
Pure domain package for the Medical Scheduling system.
"""
from .enums import Perfil, StatusConsulta
from .exceptions import (
    DomainError, AuthorizationError, ValidationError, SchedulingError
)
from .entities import (
    Usuario, Paciente, Medico, Administrador,
    Agenda, SlotAgenda, Consulta
)
from .services import AgendamentoService

__all__ = [
    "Perfil", "StatusConsulta",
    "DomainError", "AuthorizationError", "ValidationError", "SchedulingError",
    "Usuario", "Paciente", "Medico", "Administrador",
    "Agenda", "SlotAgenda", "Consulta",
    "AgendamentoService",
]
