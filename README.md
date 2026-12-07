# OpsTrack API

API REST simples em Python/Flask para acompanhamento de chamados de TI, desenvolvida ao longo das aulas de Integração e Entrega Contínua (ISW-032).

## Rotas disponíveis

- `GET /`: retorna identificação do serviço e status online.
- `GET /status`: verificação de saúde da API (`{"status": "ok"}`).
- `GET /tickets`: lista mockada de chamados de suporte.
- `GET /version`: versão atual da API (`{"versao": "0.1.0"}`).
