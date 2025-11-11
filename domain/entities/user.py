from __future__ import annotations
from dataclasses import dataclass
from typing import Optional
import uuid
from ..enum import Perfil

@dataclass
class Usuario:
    _id: str
    _nome: str
    _email: str
    _perfil: Perfil
    _telefone: Optional[str] = None
    _senha_hash: Optional[str] = None

    @property
    def id(self) -> str: return self._id

    @property
    def nome(self) -> str: return self._nome
    @nome.setter
    def nome(self, novo: str) -> None:
        if not novo or len(novo.strip()) < 3:
            raise ValueError("Nome inválido.")
        self._nome = novo.strip()

    @property
    def email(self) -> str: return self._email

    @property
    def perfil(self) -> Perfil: return self._perfil

    @property
    def telefone(self) -> Optional[str]: return self._telefone
    @telefone.setter
    def telefone(self, novo: Optional[str]) -> None:
        self._telefone = (novo or "").strip() or None

    def atualizar_senha_hash(self, senha_hash: str) -> None:
        if not senha_hash:
            raise ValueError("Hash de senha inválido.")
        self._senha_hash = senha_hash

@dataclass
class Paciente(Usuario):
    cpf_hash: Optional[str] = None
    @staticmethod
    def novo(nome: str, email: str, telefone: Optional[str] = None) -> "Paciente":
        return Paciente(
            _id=str(uuid.uuid4()),
            _nome=(nome or "").strip(),
            _email=email.lower().strip(),
            _perfil=Perfil.PACIENTE,
            _telefone=(telefone or "").strip() or None,
        )

@dataclass
class Medico(Usuario):
    especialidade: Optional[str] = None
    @staticmethod
    def novo(nome: str, email: str, especialidade: Optional[str] = None, telefone: Optional[str] = None) -> "Medico":
        return Medico(
            _id=str(uuid.uuid4()),
            _nome=(nome or "").strip(),
            _email=email.lower().strip(),
            _perfil=Perfil.MEDICO,
            _telefone=(telefone or "").strip() or None,
            especialidade=(especialidade or "").strip() or None,
        )

@dataclass
class Administrador(Usuario):
    @staticmethod
    def novo(nome: str, email: str, telefone: Optional[str] = None) -> "Administrador":
        return Administrador(
            _id=str(uuid.uuid4()),
            _nome=(nome or "").strip(),
            _email=email.lower().strip(),
            _perfil=Perfil.ADMIN,
            _telefone=(telefone or "").strip() or None,
        )
