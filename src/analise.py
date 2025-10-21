import google.generativeai as genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API")
if not GEMINI_KEY:
    raise ValueError("A chave da API do Gemini não foi encontrada. Verifique se o arquivo .env está configurado corretamente.")

genai.configure(api_key=GEMINI_KEY)

def carregar_transcricoes(json_path):
    with open(json_path, "r", encoding="utf-8") as file:
        dados = json.load(file)

    transcricoes = []
    
    for item in dados:
        transcricao = {
            "titulo": item["titulo"], 
            "transcricao": item["transcricao"]  
        }
        transcricoes.append(transcricao)
    
    return transcricoes

# Função para analisar as transcrições e entender a estrutura dos vídeos
def analisar_estrutura_videos(transcricoes):
    prompt_analise = """
    Abaixo você tem os títulos e as seguintes transcrições dos 50 Shorts mais vistos de um nicho específico.
    Seu objetivo é identificar padrões nas transcrições, em relação ao seu tema, comuns que fazem esses vídeos atraentes e eficazes.
    Com base nesses padrões, você vai sugerir um modelo de roteiro que possa ser aplicado a um novo vídeo, podendo ser utilizado para qualquer tema, que se encaixe nesse nicho.
    Considere sempre que os vídeos são curtos, impactantes e atraentes para o público.

    Aqui estão as transcrições dos vídeos:

    {transcricoes}

    Agora, responda com:
    - Uma estrutura genérica de roteiro para um vídeo curto (Shorts) que possa ser usado como base para escrever outros roteiros.
    """
    
    transcricoes_texto = "\n\n".join([f"Vídeo {i + 1}: {video['transcricao']}" for i, video in enumerate(transcricoes[:10])])  # Limitando para os 10 primeiros vídeos para evitar ultrapassar limite de tokens

    prompt = prompt_analise.format(transcricoes=transcricoes_texto)
    
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Erro ao gerar conteúdo: {e}")
        return None

# Função para salvar a estrutura de roteiro gerada
def salvar_estrutura(estrutura, pasta="estruturas"):
    if not os.path.exists(pasta):
        os.makedirs(pasta)

    filename = os.path.join(pasta, "base_geography_facts.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(estrutura)
    print(f"Estrutura de roteiro salva em {filename}")

# Função principal para gerar a estrutura de roteiro com base nas transcrições
def gerar_estrutura_de_roteiro(json_path):
    transcricoes = carregar_transcricoes(json_path)
    
    estrutura_video = analisar_estrutura_videos(transcricoes)
    
    if estrutura_video:
        salvar_estrutura(estrutura_video)
    else:
        print("Não foi possível gerar a estrutura de roteiro.")

json_path = 'geo_transcriptions.json' 
gerar_estrutura_de_roteiro(json_path)
