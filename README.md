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

## 🏗️ Orquestração n8n

O sistema utiliza um workflow avançado no n8n que atua como a "ponte" entre o utilizador e o conhecimento técnico:

1. **AI Agent**: Nó central que utiliza ferramentas (Tools) para decidir quando deve consultar a base de dados vetorial
2. **Postgres Vector Store**: Realiza a busca semântica na coluna `embedding`, filtrando dinamicamente pelo `company_id`
3. **Redis Memory**: Garante que o agente mantenha o fio da conversa, essencial para uma experiência de utilizador natural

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

# Conexão Externa (Para DBeaver ou Scripts Python)
DB_POSTGRESDB_PORT=5440
```

### 3. Inicialização da Infraestrutura (Docker)

Inicie a stack de serviços (PostgreSQL, Redis e n8n) em modo background:

```
docker-compose up -d
```

### 4. Inicialização do Banco de Dados
Conecte-se ao banco de dados via DBeaver (localhost:5440) e execute o script localizado em `sql/schema.sql`. Este script habilita a extensão de vetores e cria as tabelas necessárias com suporte a 3072 dimensões (padrão do Gemini).

### 5. Ingestão de Dados (Multi-tenant)
O projeto identifica o cliente automaticamente pelo nome do arquivo fonte em `scripts/`.
Para ingerir os dados de uma nova unidade:

1. Adicione o FAQ em `scripts/nome-da-unidade.txt`
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute: `python scripts/ingest_faq.py`


### 5. Importação do Workflow no n8n

1. Entre na n8n através da rota `http://localhost:5678`
2. Importe o ficheiro JSON localizado na pasta `/workflows`
3. Configure as credenciais:
      * Postgres: Host: db, Porta: 5432 (Rede interna Docker)
      * Google Gemini: Utilize a sua API Key

## 📁 Estrutura do Projeto
```
├── n8n_data/               # Persistência de dados e configurações do n8n
├── postgres_data/          # Persistência do banco de dados PostgreSQL
├── scripts/                # Automação de ingestão com extração de metadata
├── sql/                    # Definição do schema pgvector (3072 dimensões)
├── workflows/              # Exportação dos fluxos n8n em formato JSON
└── docker-compose.yml      # Orquestração da stack completa em Docker
```

Este projeto foi desenvolvido como parte de um portfólio focado em Engenharia de Dados e Inteligência Artificial Aplicada.