CREATE EXTENSION IF NOT EXISTS vector;

DROP TABLE IF EXISTS gym_knowledge;

CREATE TABLE gym_knowledge (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    company_id VARCHAR(50) NOT NULL,
    content TEXT NOT NULL,
    metadata JSONB,
    embedding VECTOR(3072) -- Atualizado de 768 para 3072
);

CREATE INDEX idx_gym_knowledge_company ON gym_knowledge (company_id);

CREATE TABLE IF NOT EXISTS leads (
    id SERIAL PRIMARY KEY,
    whatsapp_number TEXT UNIQUE,
    name TEXT,
    last_interaction TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    follow_up_scheduled_for TIMESTAMP WITH TIME ZONE,
    follow_up_sent BOOLEAN DEFAULT FALSE
);

