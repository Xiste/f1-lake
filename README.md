# 🏎️ F1 Champion Predictor — Pipeline de Engenharia de Dados

> Pipeline de dados end-to-end para coleta, processamento e construção de Feature Store com dados reais da Fórmula 1, com objetivo de predição de campeões. Projeto desenvolvido para aprendizado prático de Engenharia de Dados em ambiente com arquitetura similar ao mercado.

---

## 💡 Motivação

A Fórmula 1 gera um volume enorme de dados estruturados por temporada — resultados, posições de grid, pontuações, sprints — o que a torna um excelente laboratório para praticar Engenharia de Dados com dados reais e públicos.

O desafio proposto foi: **conseguimos prever o campeão de uma temporada com base apenas no histórico de desempenho dos pilotos?**

Para responder isso, foi necessário construir toda a infraestrutura de dados antes de chegar ao modelo — e é exatamente isso que esse projeto entrega.

---

## 🏗️ Arquitetura

```
FastF1 API
    │
    ▼
collect.py ──► Raw (S3/AWS)
                    │
                    ▼
                 Bronze
                    │
                    ▼
                 Silver ◄── fs_drive.sql / fs_f1_driver_all.sql
            (Feature Store)
                    │
                    ▼
              abt_champion.sql
              (Tabela Analítica)
                    │
                    ▼
              train.py 🚧
           (Em desenvolvimento)
```

A arquitetura segue o padrão **Medallion (Raw → Bronze → Silver)**, amplamente utilizado em ambientes de dados corporativos com Data Lakes.

---

## 🛠️ Tecnologias

| Categoria | Tecnologia |
|---|---|
| **Linguagem** | Python 3.x |
| **Ingestão** | FastF1, boto3 (AWS S3) |
| **Processamento** | Apache Spark (PySpark via NEKT) |
| **Armazenamento** | AWS S3, Parquet |
| **Feature Store** | SQL (BigQuery-compatível) |
| **ML (em dev.)** | scikit-learn, feature-engine |
| **Outros** | pandas, tqdm, python-dotenv, argparse |

---

## 📂 Estrutura do Projeto

```
├── collect.py            # Coleta de sessões via FastF1 API
├── sender.py             # Upload de Parquet para o Data Lake (S3)
├── main.py               # Orquestrador principal (loop contínuo a cada 6h)
├── train.py              # 🚧 Treinamento do modelo (em desenvolvimento)
├── dowloand_abt.py       # Download da ABT para treinamento local
├── sql/
│   ├── fs_drive.sql          # Feature Store — janelas temporais (10, 20, 40 sessões)
│   ├── fs_f1_driver_all.sql  # View consolidada das janelas da Feature Store
│   └── abt_champion.sql      # Tabela analítica com target flChampion
└── .env                  # Variáveis de ambiente (não versionado)
```

---

## ✅ O que está entregue

### 🔄 Coleta Automatizada (`collect.py`)
- Busca resultados de **Corridas** e **Sprints** via FastF1
- Itera por ano, rodada e tipo de sessão
- Salva localmente em **Parquet**
- Suporte a CLI com argumentos flexíveis (`--years`, `--start`, `--stop`, `--modes`)

### ☁️ Ingestão no Data Lake (`sender.py`)
- Upload para **AWS S3** via boto3
- Remove arquivos locais após upload (controle de disco)
- Organização por camada e pasta no bucket

### 🔁 Orquestração Contínua (`main.py`)
- Loop de atualização automática a cada **6 horas**
- Executa coleta → envio em sequência
- Pronto para rodar em servidor ou container

### 🧱 Feature Store com Janelas Temporais (`fs_drive.sql`)
Esse é o coração do projeto. Para cada piloto e cada data de referência, são calculadas **+45 métricas** em **4 janelas distintas**:

| Janela | Descrição |
|---|---|
| `life` | Toda a carreira do piloto |
| `last10` | Últimas 10 sessões |
| `last20` | Últimas 20 sessões |
| `last40` | Últimas 40 sessões |

Métricas incluem vitórias, pódios, pontos, posição média no grid, taxa de finalização, overtakes, poles e conversões pole → vitória — separadas por **Race** e **Sprint**.

### 🎯 Tabela Analítica — ABT (`abt_champion.sql`)
- Une Feature Store com histórico de campeões (2000–2025)
- Cria o target binário **`flChampion`**: o piloto foi campeão naquele ano?
- Base pronta para treinamento supervisionado

---

## 🚧 Em Desenvolvimento

### Modelo de Machine Learning (`train.py`)
O pipeline de dados está completo e a ABT está estruturada. A próxima etapa é finalizar o modelo preditivo:

- [ ] Análise exploratória das features
- [ ] Seleção e validação de variáveis
- [ ] Treinamento e otimização do classificador
- [ ] Avaliação com métricas (AUC-ROC, Precision, Recall)
- [ ] Registro de experimentos no MLFlow

---

## 🧠 Principais Aprendizados

- Como estruturar um **Data Lake com arquitetura Medallion** do zero
- Construção de **Feature Store temporal** com janelas de lookback em SQL puro
- Automação de pipelines de ingestão com controle de erros e reexecução
- Integração entre **FastF1**, **AWS S3** e **Apache Spark**
- Separação clara de responsabilidades entre coleta, transformação e modelagem

---

## ⚠️ Observação sobre execução local

Este projeto depende de infraestrutura AWS (S3) e de uma plataforma de dados proprietária (NEKT/Spark) para as etapas de transformação. Por isso, **não é possível rodá-lo localmente de forma completa** sem essas credenciais.

O código de coleta (`collect.py`) e envio (`sender.py`) funcionam de forma independente com as credenciais AWS configuradas no `.env`.

---

## 👤 Autor

Desenvolvido como projeto pessoal para estudo aplicado de **Engenharia de Dados** com dados reais.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-blue?style=flat&logo=linkedin)](https://linkedin.com/in/seu-perfil)
[![GitHub](https://img.shields.io/badge/GitHub-black?style=flat&logo=github)](https://github.com/seu-usuario)