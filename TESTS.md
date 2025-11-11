# Testes automatizados — MedSched

Este documento descreve os testes automatizados implementados para o projeto MedSched.

Resumo

- Framework: pytest
- Local dos testes: diretório `tests/`
- Total de testes implementados: 8

Objetivo dos testes

- Cobrir comportamentos essenciais da camada de domínio (entidades) e da lógica de agendamento (serviço).
- Validar caminhos felizes e alguns casos de erro/validação.

Arquivos de teste e explicação

- `tests/test_user.py`

  - `test_paciente_novo_sets_fields_and_normalizes_email`

    - Objetivo: verificar que `Paciente.novo` normaliza o e-mail (lower/strip), remove espaços do nome e trata telefone vazio como `None`.
    - Entrada: nome com espaços, e-mail em maiúsculas e telefone em branco.
    - Resultado esperado: nome sem espaços nas bordas, e-mail em minúsculas e telefone `None`.

  - `test_usuario_nome_setter_validation`
    - Objetivo: garantir que o setter `nome` valida e bloqueia nomes inválidos (muito curtos ou apenas espaços).
    - Resultado esperado: `ValueError` quando o nome for inválido.

- `tests/test_agenda.py`

  - `test_adicionar_e_encontrar_slot`

    - Objetivo: verificar que é possível adicionar um slot à `Agenda` e encontrá-lo com `encontrar_slot_disponivel`.

  - `test_adicionar_slot_sobreposto_levanta_erro`

    - Objetivo: garantir que adicionar um slot que se sobrepõe a outro existente lança `ValueError`.

  - `test_bloquear_desbloquear`
    - Objetivo: testar métodos `bloquear` e `desbloquear` da `Agenda` (marcar um slot como bloqueado e removê-lo).

- `tests/test_consulta_and_service.py`

  - `test_consulta_nova_intervalo_invalido`

    - Objetivo: garantir que `Consulta.nova` valida o intervalo (inicio < fim). Caso contrário, lança `ValueError`.

  - `test_agendar_e_colisao`

    - Objetivo: testar a integração entre `AgendamentoService` e `Agenda`: disponibilizar um slot, agendar uma consulta no slot e garantir que a tentativa de agendar outra consulta no mesmo intervalo cause `SchedulingError`.

  - `test_cancelar_consulta_nao_existe_levanta_validationerror`
    - Objetivo: confirmar que tentar cancelar uma consulta inexistente via `AgendamentoService.cancelar` resulta em `ValidationError`.

Como executar os testes

1. Instale o pytest (se ainda não instalado):

```powershell
python -m pip install pytest
```

2. Execute todos os testes a partir da raiz do repositório:

```powershell
python -m pytest -q
```

Comando útil para rodar um teste específico (ex.):

```powershell
python -m pytest tests/test_agenda.py::test_adicionar_e_encontrar_slot -q
```

Status atual (no momento da execução local):

- Todos os testes implementados passaram: `8 passed`.

Cobertura mínima exigida

- A atividade pedia pelo menos 3–5 testes; este conjunto contém 8 testes cobrindo entidades e serviço de agendamento.

Observações para entrega

Repository URL: <https://github.com/pCattoni11/MedSched.git>

---
