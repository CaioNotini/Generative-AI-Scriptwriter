import os
from src.extract_audio import extract_audio
from src.extract_video import extract_video
from src.transcription import transcrever_audio
from src.ideas import extrair_ideias, gerar_roteiro_por_video, carregar_estrutura_roteiro, salvar_roteiro

def main():
    url = input("Digite a URL: ")
    pasta = "vd"

    video_path, titulo = extract_video(url, pasta)

    if video_path and titulo:
        audio_path = os.path.join(pasta, "audio.mp3")
        audio_path = extract_audio(video_path, audio_path)

        if audio_path:
            texto = transcrever_audio(audio_path)

            if texto:
                transcricao_path = os.path.join(pasta, f"{titulo}.txt")
                with open(transcricao_path, "w", encoding="utf-8") as f:
                    f.write(texto)
                print(f"Transcrição salva em: {transcricao_path}")

                ideias_centrais = extrair_ideias(texto, titulo)
                print("Ideias extraídas com sucesso:")
                print(ideias_centrais)

                arquivo_estrutura = 'trained_model/base_geography_facts.txt'
                estrutura_gerada = carregar_estrutura_roteiro(arquivo_estrutura)


                if estrutura_gerada:
                    for numero_ideia, ideia in enumerate(ideias_centrais, 1):  
                        print(f"Gerando roteiro para a ideia: {ideia}")
                        roteiro = gerar_roteiro_por_video(ideia, estrutura_gerada)
                        if roteiro:
                            salvar_roteiro(roteiro, titulo, numero_ideia)

                try:
                    os.remove(transcricao_path)
                    print(f"Arquivo de transcrição {transcricao_path} excluído com sucesso.")
                except Exception as e:
                    print(f"Erro ao excluir o arquivo de transcrição: {e}")

        try:
            os.remove(video_path)
            os.remove(audio_path)
            print(f"Vídeo e áudio excluídos com sucesso.")
        except Exception as e:
            print(f"Erro ao excluir o vídeo ou áudio: {e}")

if __name__ == "__main__":
    main()
