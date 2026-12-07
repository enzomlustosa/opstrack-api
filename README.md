# OpsTrack API

API REST simples em Python/Flask para acompanhamento de chamados de TI, desenvolvida ao longo das aulas de Integração e Entrega Contínua (ISW-032).

## Rotas disponíveis

- `GET /`: retorna identificação do serviço e status online.
- `GET /status`: verificação de saúde da API (`{"status": "ok"}`).
- `GET /tickets`: lista mockada de chamados de suporte.
- `GET /usuarios`: lista mockada de usuários.
- `GET /version`: versão atual da API (`{"versao": "0.1.0"}`).

## Configuração do ambiente e qualidade (pre-commit)

1. Crie e ative o ambiente virtual:
   ```powershell
   python -m venv venv
   .env\Scripts\Activate.ps1
   ```
2. Instale as dependências e o linter/hooks:
   ```powershell
   pip install -r requirements.txt
   pip install flake8 pre-commit
   pre-commit install
   ```
3. Antes de cada commit, o hook `flake8` executa automaticamente conforme `.flake8`.
