import whisper

def transcrever_audio(audio_path, modelo="base"):
    try:
        model = whisper.load_model(modelo, device="cpu")
        # Transcreve o áudio
        result = model.transcribe(audio_path, temperature=0.0)
        texto = result["text"]
        print("Transcrição concluída com sucesso!")
        return texto
    except Exception as e:
        print(f"Erro ao transcrever o áudio: {e}")
        return None
