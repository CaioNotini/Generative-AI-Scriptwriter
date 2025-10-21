import pytubefix
import os
import re
from src.utils import limpar_nome

def extract_video(url, pasta="vd"):
    if not os.path.exists(pasta):
        os.makedirs(pasta)

    try:
        yt = pytubefix.YouTube(url)
        titulo = limpar_nome(yt.title)
        video_path = os.path.join(pasta, f"{titulo}.mp4")
        yt.streams.get_highest_resolution().download(output_path=pasta, filename=f"{titulo}.mp4")
        print(f"Vídeo baixado com sucesso: {video_path}")
        return video_path, titulo
    except Exception as e:
        print(f"Erro ao baixar o vídeo: {e}")
        return None, None
