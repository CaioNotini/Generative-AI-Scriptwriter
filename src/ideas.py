import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API")
if not GEMINI_KEY:
    raise ValueError("A chave da API do Gemini não foi encontrada. Verifique se o arquivo .env está configurado corretamente.")

genai.configure(api_key=GEMINI_KEY)

def extrair_ideias(transcricao_texto, titulo_video):
    prompt = f"""
Você receberá a transcrição de um vídeo longo.

Leia toda a transcrição e:
- Com base no título do vídeo: "{titulo_video}", me dê 5 ideias para vídeos curtos que poderiam ser feitos com ideias similares à ideia principal do vídeo, aos quais sejam atraentes para o público consumidor de TikTok e YouTube.

Aqui está o texto:
\"\"\" {transcricao_texto} \"\"\" 

Me de as 5 ideias, uma por linha, sem formatação ou explicações adicionais. Apenas as ideias, e nada mais.
"""
    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content(prompt)
    
    ideias = response.text.strip().split("\n")
    
    ideias = [ideia.strip() for ideia in ideias if ideia.strip()]  # Remover espaços extras e ideias vazias
    
    return ideias


def salvar_ideias(ideias_centrais, titulo, pasta="ideas"):
    if not os.path.exists(pasta):
        os.makedirs(pasta)

    filename = os.path.join(pasta, f"{titulo}.txt")
    
    with open(filename, "w", encoding="utf-8") as f:
        for i, ideia in enumerate(ideias_centrais, start=1):
            f.write(f"{i}. {ideia}\n")
    
    print(f"Ideias centrais salvas em {filename}")



def carregar_estrutura_roteiro(arquivo_estrutura):
    try:
        with open(arquivo_estrutura, "r", encoding="utf-8") as file:
            estrutura = file.read()
        return estrutura
    except FileNotFoundError:
        print(f"Erro: O arquivo não foi encontrado.")
        return None

def gerar_roteiro_por_video(tema, estrutura_gerada):


    prompt_roteiro = f"""
    Eu sou um criador de conteúdo no YouTube e preciso gerar um roteiro para um vídeo curto (Shorts). O vídeo precisa ter uma alta taxa de retenção, ser impactante e interessante para o público brasileiro, especialmente focado em um tema de curiosidades geográficas. 

    A estrutura do roteiro deve seguir este modelo, com base nas informações extraídas da estrutura carregada:

    **Estrutura do Roteiro:**
    \"\"\" {estrutura_gerada} \"\"\"

    **Tema do Vídeo:**
    \"\"\" {tema} \"\"\"


    Os roteiros devem ser feitos para vídeos de no mínimo 200 palavras para ser falado em, no minimo 1 minuto, e entregues sem formatação, apenas o texto puro, sem emojis, sem o intervalo de tempo de cada parte, sem explicações ou formatações adicionais pronto para leitura e audio. Utilize uma variação de pontuação e palavras em caixa alta e palavras em letra minuscula, quando necessario para dar diferentes entonação a fala.
        """
    
    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content(prompt_roteiro)
    return response.text.strip()

def salvar_roteiro(roteiro, titulo_video, numero_ideia, pasta="scripts"):
    if not os.path.exists(pasta):
        os.makedirs(pasta)

    nome_arquivo = f"ideia{numero_ideia}-{titulo_video}.txt"
    nome_arquivo = nome_arquivo.replace(":", "_").replace("/", "_")
    caminho_arquivo = os.path.join(pasta, nome_arquivo)

    with open(caminho_arquivo, "w", encoding="utf-8") as file:
        file.write(roteiro)
    
    print(f"Roteiro salvo em {caminho_arquivo}")

