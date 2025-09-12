# Domain Layer — Sistema de Agendamento de Consultas Médicas

Implementação da **camada de domínio** em Python para um sistema de agendamento de consultas médicas.  
A camada é **pura** (sem dependências de frameworks ou persistência), contendo apenas entidades, regras de negócio e serviços.

---

## 📂 Estrutura de Pastas

```sh
medsched
├── domain/
│   ├── __init__.py
│   ├── enums.py              # Enumerações: Perfil, StatusConsulta
│   ├── exceptions.py         # Exceções específicas do domínio
│   ├── entities/             # Entidades de domínio (ricos em regra de negócio)
│   │   ├── __init__.py
│   │   ├── user.py           # Usuario, Paciente, Medico, Administrador
│   │   ├── agenda.py         # Agenda, SlotAgenda
│   │   └── appointment.py       # Consulta
│   └── services/             # Serviços de orquestração de regras
│       ├── __init__.py
│       └── scheduling_service.py  # AgendamentoService
└── README.md         # Esse arquivo
```

---

## 🔑 Principais Conceitos

### Entities (`domain/entities/`)
- **Usuario** (classe base) → estendida em:
  - **Paciente** (com `cpf_hash` protegido),
  - **Medico** (com `especialidade`),
  - **Administrador**.
- **Agenda** → gerencia slots de atendimento (`adicionar_slot`, `bloquear`, `desbloquear`, `encontrar_slot_disponivel`).
- **Consulta** → controla o ciclo de vida de uma consulta (`confirmar`, `cancelar`, `remarcar`, `anotar`).

### Enums (`domain/enums.py`)
- **Perfil**: PACIENTE | MEDICO | ADMIN
- **StatusConsulta**: AGENDADA | CONFIRMADA | CANCELADA | REMARCADA | REALIZADA

### Services (`domain/services/`)
- **AgendamentoService** → orquestra regras de negócio:
  - Disponibilizar/bloquear horários
  - Agendar consulta em slot válido
  - Confirmar, cancelar e remarcar
  - Histórico de paciente
  - Consultas de um médico

---

## ⚖️ Regras Modeladas

- Apenas **slots válidos e não bloqueados** podem ser usados.
- Não pode haver **sobreposição de consultas ativas** (AGENDADA/CONFIRMADA).
- **Cancelamento** só é permitido para consultas futuras.
- **Remarcação**: a consulta antiga vira `REMARCADA` e é criada uma nova no novo horário.
- Dados sensíveis (ex.: CPF) representados como **hash** (responsabilidade de outra camada persistir de forma segura).

---

## 🚀 Exemplo de Uso

```python
from datetime import datetime, timedelta
from domain.entities import Paciente, Medico
from domain.services import AgendamentoService

svc = AgendamentoService()

# Criar usuários
med = Medico.novo("Dra. Ana", "ana@clinic.example", especialidade="Cardiologia")
pac = Paciente.novo("João Silva", "joao@example.com")

# Definir slot de 30min
inicio = datetime(2025, 10, 1, 9, 0)
fim = inicio + timedelta(minutes=30)
svc.disponibilizar_slot(med, inicio, fim)

# Agendar e confirmar
consulta = svc.agendar(pac, med, inicio, fim)
svc.confirmar(consulta.id)

print("Consulta criada:", consulta.id, consulta.status.value)
```

---

## ✅ Próximos Passos

* Implementar **repositórios** (SQL/NoSQL).
* Criar camada de **aplicação** (REST/CLI).
* Adicionar testes de unidade (pytest).

---

> Essa camada de domínio atende diretamente aos requisitos funcionais de agendamento, cancelamento, confirmação e remarcação de consultas, garantindo **regras de negócio encapsuladas e independentes de tecnologia**.
