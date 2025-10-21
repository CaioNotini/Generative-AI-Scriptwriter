import google.generativeai as genai
from dotenv import load_dotenv
import os
import re

# Carrega variáveis do .env
load_dotenv()
GEMINI_KEY = os.getenv("GEMINI_API")

if not GEMINI_KEY:
    raise ValueError("A chave da API do Gemini não foi encontrada. Verifique se o arquivo .env está configurado corretamente.")

genai.configure(api_key=GEMINI_KEY)

def extrair_momentos_chave(roteiro: str):
    prompt = f"""
Você é um editor experiente de vídeos curtos para TikTok.

Extraia os momentos mais impactantes e visuais do roteiro abaixo. Eles serão usados para buscar clipes e imagens de apoio que representem essas ações ou ideias.

Apenas retorne as frases-chave, com ênfase em cenas visuais, locais, eventos ou ações. 
Formato: **uma frase por linha**, sem numeração, sem explicações, sem formatação.

Roteiro:
\"\"\"{roteiro}\"\"\"
"""
    model = genai.GenerativeModel("gemini-1.5-flash")  # ou "gemini-1.5-pro" se preferir
    response = model.generate_content(prompt)
    
    linhas = response.text.strip().split("\n")
    
    # Remove números ou bullets do início
    momentos = [
        re.sub(r"^\d+[\).\-\s]*", "", linha).strip()
        for linha in linhas if linha.strip()
    ]
    return momentos

def carregar_roteiro(arquivo_roteiro):
    try:
        with open(arquivo_roteiro, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("Erro: arquivo de roteiro não encontrado.")
        return None

def salvar_momentos(momentos, caminho_saida='momentos_chave.txt'):
    with open(caminho_saida, "w", encoding="utf-8") as file:
        for momento in momentos:
            file.write(momento + "\n")
    print(f"Momentos-chave salvos em: {caminho_saida}")

# Caminho do roteiro (altere conforme necessário)
arquivo_roteiro = 'roteiros/ideia3-15 Incredible Geography Facts About The US.txt'

roteiro = carregar_roteiro(arquivo_roteiro)
if roteiro:
    momentos_chave = extrair_momentos_chave(roteiro)
    salvar_momentos(momentos_chave)
