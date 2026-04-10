from google import genai
from google.genai import types
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

# Configurações do Banco e API
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")
DB_HOST = "localhost"
DB_PORT = "5440"

# Inicializa o novo cliente SDK
client = genai.Client(api_key=GOOGLE_API_KEY)

def get_embedding(text):
    """Gera o vetor usando o SDK novo e o modelo gemini-embedding-001"""
    result = client.models.embed_content(
        model="gemini-embedding-001", # Modelo confirmado pelo seu diagnóstico
        contents=text,
        config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT")
    )
    # No novo SDK, acessamos os valores diretamente
    return result.embeddings[0].values

def save_to_db(content, embedding, company_id):
    """Salva os dados vinculando-os ao ID da empresa específica"""
    conn = psycopg2.connect(
        dbname=DB_NAME, user=DB_USER, password=DB_PASS, host=DB_HOST, port=DB_PORT
    )
    cur = conn.cursor()
    
    query = """
        INSERT INTO gym_knowledge (content, embedding, company_id, metadata) 
        VALUES (%s, %s, %s, %s)
    """
    cur.execute(query, (content, embedding, company_id, None))
    
    conn.commit()
    cur.close()
    conn.close()

def run_ingestion(file_path):
    if not os.path.exists(file_path):
        print(f"❌ Erro: Arquivo {file_path} não encontrado.")
        return

    # Extrai o company_id do nome do arquivo
    company_id = os.path.splitext(os.path.basename(file_path))[0]

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]

    print(f"🚀 Iniciando ingestão Multi-tenant (SDK Moderno)")
    print(f"🏢 Empresa: {company_id} | Modelo: gemini-embedding-001")
    
    for line in lines:
        print(f"🔹 Processando: {line[:50]}...")
        vector = get_embedding(line)
        save_to_db(line, vector, company_id)
    
    print(f"\n✅ Ingestão de '{company_id}' concluída!")

if __name__ == "__main__":
    PATH_FAQ = os.path.join("scripts", "powerflow-guarulhos.txt")
    run_ingestion(PATH_FAQ)