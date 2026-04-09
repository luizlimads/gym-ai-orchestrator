# 🏋️ GymAI Orchestrator
### Atendimento Inteligente para Academias com RAG, n8n e Google Gemini

Este repositório contém a solução completa para um sistema de atendimento automatizado voltado a academias. O projeto utiliza **IA Generativa** com a técnica de **RAG (Retrieval-Augmented Generation)** para fornecer respostas precisas baseadas em uma base de conhecimento (FAQ), garantindo que o bot forneça informações reais sobre planos, horários e regras da unidade.



## 🎯 Funcionalidades
* **Agente de IA Contextual**: Responde dúvidas sobre planos, equipamentos e localização usando dados técnicos da academia.
* **Memória de Curto Prazo**: Mantém o contexto da conversa (ex: saber de qual plano o usuário está falando) utilizando **Redis**.
* **Busca Semântica (RAG)**: Consulta informações em um banco de dados vetorial (**pgvector**) para embasar as respostas.
* **Follow-up Automático**: Fluxo de agendamento para envio de mensagens de engajamento 24 horas após o último contato.
* **Infraestrutura Replicável**: Todo o ambiente é orquestrado via **Docker**, facilitando o deploy e a escalabilidade.

## 🛠️ Tecnologias
* **Orquestração de Workflows**: [n8n](https://n8n.io/)
* **LLM & Embeddings**: [Google Gemini API](https://aistudio.google.com/)
* **Banco de Dados**: PostgreSQL 16 + `pgvector`
* **Cache e Gestão de Contexto**: Redis
* **Containerização**: Docker & Docker Compose

## 🏗️ Arquitetura do Sistema

O projeto segue o fluxo: 
1. O usuário envia uma mensagem.
2. O n8n converte a dúvida em um vetor (embedding) via Gemini.
3. O PostgreSQL busca o trecho do FAQ mais similar.
4. O Gemini gera a resposta final baseada no contexto encontrado.

## 🚀 Como Iniciar

### 1. Pré-requisitos
* Docker e Docker Compose instalados.
* Google API Key (Obtenha gratuitamente no [Google AI Studio](https://aistudio.google.com/)).

### 2. Configuração do Ambiente
Clone o repositório e crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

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

### 3. Subindo a Infraestrutura
No terminal (PowerShell ou Bash), execute: `docker-compose up -d`

*Nota: Para evitar conflitos com instalações locais de PostgreSQL, este projeto mapeia o banco de dados para a porta externa 5440.*

### 4. Inicialização do Banco de Dados
Conecte-se ao banco de dados via DBeaver (localhost:5440) e execute o script localizado em `sql/schema.sql`. Este script habilita a extensão de vetores e cria as tabelas necessárias com suporte a 768 dimensões (padrão do Gemini).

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