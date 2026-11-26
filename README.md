# Clínica Veterinária — Arquitetura em Microsserviços

Projeto da disciplina **Sistemas Distribuídos** (Centro Universitário SATC).
Back-end em **Python, Flask, Flask-SQLAlchemy (SQLite)**, API REST com JSON, testado com **REST Client** (VS Code).

## 1. Requisitos

### Propósito do sistema
Gerenciar o atendimento de uma clínica veterinária: cadastro de tutores, pets e veterinários, e o agendamento de consultas com lançamento automático do valor na dívida do tutor.

### Usuários
- **Recepcionista**: cadastra tutores e pets, agenda e cancela consultas.
- **Veterinário**: consulta suas informações e as consultas agendadas.
- **Gerente da clínica**: acompanha o cadastro de profissionais e a dívida dos tutores.

### Requisitos funcionais
- **RF01** Cadastrar, listar, consultar, atualizar e remover tutores.
- **RF02** Cadastrar, listar, consultar, atualizar e remover pets, vinculados a um tutor ativo.
- **RF03** Cadastrar, listar, consultar, atualizar e remover veterinários (CRMV único).
- **RF04** Ao consultar um pet, exibir os dados do tutor.
- **RF05** Agendar consulta validando que o pet e o veterinário estão ativos.
- **RF06** Ao agendar uma consulta, somar o valor à dívida do tutor.
- **RF07** Cancelar consulta, abatendo o valor da dívida do tutor.
- **RF08** Impedir a remoção de tutor com dívida em aberto.
- **RF09** Responder com erro claro (503) quando outro serviço estiver indisponível.

## 2. Descritivo técnico

| Serviço | Pasta | Porta | Banco SQLite | Função |
|---|---|---|---|---|
| Tutores | `servico_tutores` | 5001 | `tutores.db` | Cadastro de tutores e controle da dívida |
| Pets | `servico_pets` | 5002 | `pets.db` | Cadastro de pets (guarda só o `tutor_id`) |
| Veterinários | `servico_veterinarios` | 5003 | `veterinarios.db` | Cadastro de veterinários |
| Consultas | `servico_consultas` | 5004 | `consultas.db` | Agendamento/cancelamento; orquestra as integrações |

Cada serviço tem `app.py`, `models.py`, `regras.py`, `rotas.py` e `requirements.txt`; os que chamam outros serviços têm também `integracao.py` (requests com **timeout de 5 s**, novas tentativas e mensagem de erro clara) e `<nome>_helper.py`.

Regras seguidas: um serviço nunca acessa o banco do outro (só HTTP); só o `id` do outro serviço é guardado (sem ForeignKey entre bancos); endereços dos outros serviços em variáveis de ambiente (`TUTORES_URL`, `PETS_URL`, `VETERINARIOS_URL`), com padrão `http://127.0.0.1:<porta>`.

### Integrações

| # | Tipo | Origem → Destino | Descrição |
|---|---|---|---|
| 1 | GET | Pets → Tutores | `GET /api/pets/<id>` busca o tutor e o inclui na resposta |
| 2 | GET | Consultas → Pets | Ao agendar, busca o pet e valida se está ativo (e obtém o tutor) |
| 3 | GET | Consultas → Veterinários | Ao agendar, valida se o veterinário está ativo |
| 4 | PATCH | Consultas → Tutores | Ao agendar, soma o valor na dívida (`PATCH /api/tutores/<id>/divida`) |

Extras: Pets também valida o tutor ao cadastrar um pet (GET).

### Tratamento de falhas
- **Compensação (rollback):** se o PATCH da dívida falhar, a consulta salva é desfeita.
- **Nova tentativa:** GETs tentam 2 vezes; o abatimento no cancelamento tenta 3 vezes.
- **Erro claro:** serviço fora do ar → `503 {"erro": "Serviço 'tutores' indisponível: ..."}`.
- **Observabilidade:** logs padronizados `<<<` (recebido) e `>>>` (respondeu/chamando) em cada terminal, com `!!!` para falhas.

## 3. Como executar

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r servico_tutores/requirements.txt
```

Inicie os 4 serviços: botão **Iniciar os 4 serviços** em Executar e Depurar, ou `py iniciar_todos.py`.
Depois abra `testes.http` (extensão REST Client) e clique em **Send Request**.

Dados de exemplo são criados automaticamente (tutores 1–3, pets 1–4, veterinários 1–3), úteis também no Render, onde o disco é temporário.

## 4. Publicação no Render
Um Web Service por pasta: **Root Directory** = pasta do serviço; **Build** `pip install -r requirements.txt`; **Start** `gunicorn app:app`.
Variáveis de ambiente (URLs públicas): em `servico_pets` → `TUTORES_URL`; em `servico_consultas` → `PETS_URL`, `VETERINARIOS_URL`, `TUTORES_URL`.
No plano gratuito o serviço hiberna: faça a primeira chamada antes da demonstração.

## Links do Projeto Publicado

- **Repositório GitHub**: https://github.com/TheYuri01/Arquitetura-microsservicos
- **Serviço de Tutores**: https://clinica-tutores.onrender.com
- **Serviço de Pets**: https://clinica-pets.onrender.com
- **Serviço de Veterinários**: https://clinica-veterinarios.onrender.com
- **Serviço de Consultas**: https://clinica-consultas.onrender.com

Para testar se a API está funcionando, cole a url no navegador e adicione ao final dela: /api/health
Por exemplo: https://clinica-consultas.onrender.com/api/health
