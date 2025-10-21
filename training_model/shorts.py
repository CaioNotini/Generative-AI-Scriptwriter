import json
from googleapiclient.discovery import build
from src.extract_video import extract_video
from src.extract_audio import extract_audio
from src.transcription import transcrever_audio
from dotenv import load_dotenv
from src.utils import limpar_nome
import os

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API")

youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)

def garantir_pasta_audio(pasta="audio"):
    if not os.path.exists(pasta):
        os.makedirs(pasta)

def buscar_shorts_por_nicho(nicho, max_results=50):
    request = youtube.search().list(
        part="snippet",
        q=nicho,  
        type="video", 
        videoDuration="short", 
        maxResults=max_results,
        order="viewCount",
        relevanceLanguage="pt"  
    )
    response = request.execute()

    videos = []
    for item in response['items']:
        titulo = item['snippet']['title']
        descricao = item['snippet']['description']

        video_data = {
            "video_id": item['id']['videoId'],
            "titulo": titulo,
            "descricao": descricao,
            "canal": item['snippet']['channelTitle'],
            "data_publicacao": item['snippet']['publishedAt'],
            "thumbnail": item['snippet']['thumbnails']['high']['url'],
        }
        videos.append(video_data)

    return videos

# Função para buscar e processar vídeos Shorts
def buscar_e_processar_shorts(nicho):
    videos_shorts = buscar_shorts_por_nicho(nicho, max_results=50)
    shorts_transcritos = []

    for video in videos_shorts:
        video_url = f"https://www.youtube.com/watch?v={video['video_id']}"
        print(f"Processando vídeo: {video['titulo']}")

        video_path, titulo = extract_video(video_url)

        if video_path:
            garantir_pasta_audio()

            nome_audio = f"{limpar_nome(titulo)}.mp3"
            audio_path = os.path.join("audio", nome_audio)

            audio_path = extract_audio(video_path, audio_path)

            if audio_path:
                transcricao = transcrever_audio(audio_path)

                if transcricao:
                    video['transcricao'] = transcricao
                    shorts_transcritos.append(video)

                os.remove(audio_path)

            os.remove(video_path)

    return shorts_transcritos

shorts_transcritos = buscar_e_processar_shorts("geography facts")

with open("shorts_transcritos_geography_facts.json", "w", encoding="utf-8") as f:
    json.dump(shorts_transcritos, f, ensure_ascii=False, indent=4)

print("Shorts transcritos salvos no arquivo JSON")
  