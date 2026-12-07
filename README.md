# 📊 Crypto Data Pulse — Pipeline de Dados e Dashboard Analítico

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) [![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-green.svg)](LICENSE)

## 📌 Visão Geral

O **Crypto Data Pulse** é um projeto de engenharia de dados ponta a ponta que simula um fluxo real de mercado financeiro, desde a ingestão de dados públicos até a visualização analítica em dashboard interativo.

O objetivo principal foi construir uma solução prática que integra:

- Coleta de dados de mercado em tempo real via API pública
- Processamento e transformação de dados com Python
- Persistência em banco de dados PostgreSQL
- Cálculo de métricas financeiras
- Visualização interativa com Streamlit

---

## 🧠 Problema Resolvido

Em cenários reais de análise de ativos financeiros, dados costumam estar dispersos, sem estrutura e sem camada analítica pronta.

Este projeto resolve esse problema ao:

- Centralizar dados em banco relacional
- Automatizar processamento de métricas
- Permitir exploração visual de séries temporais
- Reduzir dependência de análises manuais em planilhas

---

## 🏗️ Arquitetura do Projeto

```

crypto-data-pulse/
│
├── analysis/
│   ├── insights.py        # Geração de insights analíticos
│   └── metrics.py         # Cálculo de métricas financeiras
│
├── dashboard/
│   └── app.py             # Interface Streamlit
│
├── database/
│   └── connection.py      # Conexão com PostgreSQL
│
├── etl/
│   ├── extract.py         # Coleta de dados
│   ├── transform.py       # Processamento
│   └── load.py            # Persistência
│
├── data_ingestion/
│   └── coingecko_api.py   # Coleta via API CoinGecko
│
├── utils/
│   └── logger.py
│
├── main.py                # Orquestração do pipeline
├── .env.example           # Modelo das variáveis de ambiente
└── README.md

```

---

## 🔄 Fluxo de Dados

1. **Extração**
   - Dados de mercado são coletados via API pública de criptomoedas

2. **Transformação**
   - Normalização de dados
   - Cálculo de métricas como:
     - retorno diário
     - média móvel
     - volatilidade

3. **Carga (Load)**
   - Persistência dos dados em PostgreSQL

4. **Visualização**
   - Dashboard interativo em Streamlit com:
     - evolução de preço
     - tendência
     - volatilidade
     - insights automáticos

---

## 📊 Dashboard

<p align="center">
  <img src="docs/dashboard.png" alt="Dashboard do Crypto Data Pulse com preço do Bitcoin, média móvel, volatilidade e insights automáticos" width="720">
</p>

O dashboard fornece uma visão analítica dos dados com:

- Série temporal de preços
- Média móvel de tendência
- Indicadores de volatilidade
- KPIs financeiros
- Insights automáticos gerados pelo sistema

---

## 🧪 Tecnologias Utilizadas

- Python
- Pandas
- SQLAlchemy
- PostgreSQL
- Streamlit
- Plotly
- dotenv
- APIs públicas de dados financeiros

---

## 📌 Principais Features

- Pipeline de dados completo (ETL)
- Persistência em banco relacional
- Análise de séries temporais
- Dashboard interativo
- Cálculo de métricas financeiras
- Sistema modular e extensível

---

## 📈 Insights Gerados

O sistema gera automaticamente:

- Maior preço no período
- Menor preço no período
- Melhor e pior dia do ativo
- Tendências de curto prazo

---

## ▶️ Como executar

**Pré-requisitos:** Python 3.11+ e um PostgreSQL acessível (local ou em nuvem).

```bash
git clone https://github.com/euwalteraugusto/crypto-data-pulse.git
cd crypto-data-pulse
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

1. Copie `.env.example` para `.env` e preencha `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` e `DB_NAME` com os dados do seu banco.
2. Rode o pipeline (coleta os últimos 365 dias do Bitcoin na CoinGecko, calcula as métricas e grava no PostgreSQL):

```bash
python main.py
```

3. Abra o dashboard:

```bash
streamlit run dashboard/app.py
```

> A API pública da CoinGecko tem limite de requisições; se receber `Erro na API: 429`, aguarde alguns minutos e rode de novo.

---

## 🚀 Possíveis Evoluções

- Orquestração com Airflow
- Containerização com Docker
- Suporte a múltiplos ativos (BTC, ETH, etc.)
- Deploy em nuvem (AWS/GCP)
- Alertas automáticos de mercado
- KPIs financeiros avançados (Sharpe Ratio, Drawdown)

---

## 👨‍💻 Autor

**Walter Fonseca**

- LinkedIn: [walteraugusto](https://www.linkedin.com/in/walteraugusto)

---

## 📎 Objetivo do Projeto

Este projeto foi desenvolvido com foco em aprendizado prático de engenharia de dados, simulação de pipeline real e construção de portfólio técnico para área de dados e software.

---
