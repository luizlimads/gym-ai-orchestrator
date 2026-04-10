import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print("--- Modelos Disponíveis para Embeddings ---")
try:
    for m in genai.list_models():
        if 'embedContent' in m.supported_generation_methods:
            print(f"Nome: {m.name} | Versão: {m.version}")
except Exception as e:
    print(f"Erro ao listar modelos: {e}")