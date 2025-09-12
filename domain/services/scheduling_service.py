from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional

from ..entities import Agenda, Consulta, Medico, Paciente, SlotAgenda
from ..enums import StatusConsulta
from ..exceptions import SchedulingError, ValidationError

@dataclass
class AgendamentoService:
    """Regras de negócio de agendamentos (coleções em memória)."""
    agendas: Dict[str, Agenda] = field(default_factory=dict)
    consultas: Dict[str, Consulta] = field(default_factory=dict)

    def criar_agenda_se_nao_existir(self, medico: Medico) -> Agenda:
        if medico.id not in self.agendas:
            self.agendas[medico.id] = Agenda(medico_id=medico.id)
        return self.agendas[medico.id]

    def disponibilizar_slot(self, medico: Medico, inicio: datetime, fim: datetime) -> None:
        self.criar_agenda_se_nao_existir(medico).adicionar_slot(inicio, fim)

    def bloquear_horario(self, medico: Medico, inicio: datetime, fim: datetime) -> None:
        self.criar_agenda_se_nao_existir(medico).bloquear(inicio, fim)

    def desbloquear_horario(self, medico: Medico, inicio: datetime, fim: datetime) -> None:
        self.criar_agenda_se_nao_existir(medico).desbloquear(inicio, fim)

    def horarios_disponiveis(self, medico: Medico) -> List[SlotAgenda]:
        return [s for s in self.criar_agenda_se_nao_existir(medico).slots() if not s.bloqueado]

    def agendar(self, paciente: Paciente, medico: Medico, inicio: datetime, fim: datetime) -> Consulta:
        agenda = self.criar_agenda_se_nao_existir(medico)
        slot = agenda.encontrar_slot_disponivel(inicio, fim)
        if not slot:
            raise SchedulingError("Horário indisponível na agenda do médico.")

        for c in self.consultas.values():
            if c.medico_id == medico.id and c.status in (StatusConsulta.AGENDADA, StatusConsulta.CONFIRMADA):
                colide = not (fim <= c.inicio or c.fim <= inicio)
                if colide:
                    raise SchedulingError("Há outra consulta que colide com este horário.")

        consulta = Consulta.nova(paciente.id, medico.id, inicio, fim)
        self.consultas[consulta.id] = consulta
        return consulta

    def cancelar(self, consulta_id: str, agora: Optional[datetime] = None) -> Consulta:
        consulta = self._obter(consulta_id)
        consulta.cancelar(agora=agora)
        return consulta

    def confirmar(self, consulta_id: str) -> Consulta:
        consulta = self._obter(consulta_id)
        consulta.confirmar()
        return consulta

    def remarcar(self, consulta_id: str, novo_inicio: datetime, novo_fim: datetime) -> Consulta:
        antiga = self._obter(consulta_id)
        paciente_id, medico_id = antiga.paciente_id, antiga.medico_id
        antiga.remarcar(novo_inicio, novo_fim)
        fake_pac = type("FakePac", (), {"id": paciente_id})()
        fake_med = type("FakeMed", (), {"id": medico_id})()
        return self.agendar(fake_pac, fake_med, novo_inicio, novo_fim)

    def historico_do_paciente(self, paciente: Paciente) -> List[Consulta]:
        return [c for c in self.consultas.values() if c.paciente_id == paciente.id]

    def consultas_do_medico(self, medico: Medico) -> List[Consulta]:
        return [c for c in self.consultas.values() if c.medico_id == medico.id]

    def _obter(self, consulta_id: str) -> Consulta:
        if consulta_id not in self.consultas:
            raise ValidationError("Consulta não encontrada.")
        return self.consultas[consulta_id]
