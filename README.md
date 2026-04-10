# 🏋️ GymAI Orchestrator
### Atendimento Inteligente Multi-tenant com RAG e Google Gemini

Este repositório contém uma solução de nível empresarial para atendimento automatizado em academias. O projeto utiliza **IA Generativa** com a técnica de **RAG (Retrieval-Augmented Generation)** e uma arquitetura **Multi-tenant**, permitindo que uma única infraestrutura gerencie o atendimento de múltiplas unidades ou marcas de forma isolada e segura.



## 🎯 Funcionalidades
* **Arquitetura Multi-tenant**: Isolamento lógico de dados por unidade (`company_id`), permitindo escalar para múltiplos clientes.
* **Agente de IA Contextual**: Respostas precisas baseadas em fontes da verdade específicas de cada academia.
* **Busca Semântica de Alta Densidade**: Uso de vetores de **3072 dimensões** para máxima precisão na recuperação de informações.
* **Memória e Contexto**: Gestão de histórico de conversas utilizando **Redis**.
* **Infraestrutura Moderna**: Orquestração via **Docker** e integração com o novo SDK `google-genai`.

## 🛠️ Tecnologias
* **Orquestração**: [n8n](https://n8n.io/)
* **LLM & Embeddings**: [Google Gemini API](https://aistudio.google.com/) (Modelo `gemini-embedding-001`)
* **Banco de Dados**: PostgreSQL 16 + `pgvector` (Vetores de 3072D)
* **Cache**: Redis
* **Linguagem**: Python 3.11+

## 🏗️ Arquitetura de Dados

O sistema utiliza vetores de alta densidade para representar o conhecimento. Diferente de modelos legados de 768 dimensões, a configuração atual utiliza o estado da arte do Google para garantir que nuances contratuais e de preços sejam compreendidas com exatidão pelo agente.

## 🚀 Como Iniciar

### 1. Pré-requisitos
* Docker e Docker Compose.
* Google API Key (v1 / v1beta).

### 2. Configuração do Ambiente
Clone o repositório e configure o arquivo `.env`:

```
# Banco de Dados
POSTGRES_USER=usuario_admin
POSTGRES_PASSWORD=sua_senha_forte
POSTGRES_DB=gym_automation

# Configuração n8n
N8N_HOST=localhost
GOOGLE_API_KEY=sua_chave_do_gemini_aqui

# Porta interna para o n8n se comunicar com o DB
DB_POSTGRESDB_PORT=5432
```

### 3. Ingestão de Dados (Multi-tenant)
O projeto identifica o cliente automaticamente pelo nome do arquivo fonte em `scripts/`.
Para ingerir os dados de uma nova unidade:

1. Adicione o FAQ em `scripts/nome-da-unidade.txt`
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute: `python scripts/ingest_faq.py`


### 4. Inicialização do Banco de Dados
Conecte-se ao banco de dados via DBeaver (localhost:5440) e execute o script localizado em `sql/schema.sql`. Este script habilita a extensão de vetores e cria as tabelas necessárias com suporte a 3072 dimensões (padrão do Gemini).

## 📁 Estrutura do Projeto
```
├── n8n_data/               # Persistência de dados do n8n
├── postgres_data/          # Persistência do banco de dados (PostgreSQL)
├── prompts/                # Engenharia de prompt para o agente
├── scripts/                # Scripts Python para ingestão de FAQ
├── sql/                    # Scripts de definição de schema e tabelas
└── docker-compose.yml      # Definição da stack de serviços Docker
```

Este projeto foi desenvolvido como parte de um portfólio focado em Engenharia de Dados e Inteligência Artificial Aplicada.