import subprocess
import os

def extract_audio(video_path, audio_path):
    try:
        # Usa o ffmpeg para extrair o áudio do vídeo
        subprocess.run(['ffmpeg', '-i', video_path, '-q:a', '0', '-map', 'a', audio_path], check=True)
        print(f"Áudio extraído com sucesso: {audio_path}")
        return audio_path
    except Exception as e:
        print(f"Erro ao extrair o áudio: {e}")
        return None
