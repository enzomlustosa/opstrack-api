![CI](https://github.com/enzomlustosa/opstrack-api/actions/workflows/ci.yml/badge.svg)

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
   .\venv\Scripts\Activate.ps1
   ```
2. Instale as dependências de desenvolvimento e ative o hook:
   ```powershell
   pip install -r requirements-dev.txt
   pre-commit install
   ```

## Rodando os testes

Com o ambiente virtual ativo e `requirements-dev.txt` instalado:

```powershell
pytest --cov=app --cov-report=term-missing --cov-fail-under=85
```

- **Critério de cobertura (`--cov-fail-under=85`):** O corte mínimo foi definido em **85%** porque garante cobertura integral de todas as rotas HTTP (`/`, `/status`, `/tickets`, `/usuarios`, `/version`) sem exigir cobertura artificial do bloco `if __name__ == '__main__':` (`app.run(debug=True)`), que só executa quando o servidor é iniciado manualmente fora do `test_client()`.

## Rodando com Docker

1. Construa a imagem na raiz do projeto:
   ```bash
   docker build -t opstrack-api:0.1.0 .
   ```
2. Suba o container em segundo plano publicando a porta `8000` do host para a porta `8000` do container:
   ```bash
   docker run -d --name opstrack -p 8000:8000 opstrack-api:0.1.0
   ```
3. Teste a API e confira a saúde/usuário do container:
   ```bash
   curl http://localhost:8000/status
   docker ps
   docker exec opstrack whoami
   ```
4. Para parar e remover o container ao finalizar:
   ```bash
   docker stop opstrack
   docker rm -f opstrack
   ```
