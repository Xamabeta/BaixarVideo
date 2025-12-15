from pytubefix import YouTube
import os

def on_progress(stream, chunk, bytes_remaining):
    bytes_downloaded = stream.filesize - bytes_remaining
    percentage = (int)(bytes_downloaded * 100 / stream.filesize)
    print(f"Progresso: {percentage}%")

def download_video(url):
    yt = YouTube(url, on_progress_callback=on_progress)
    print(f"Título do vídeo: {yt.title}")
    
    # Mostrar opções de qualidade
    streams = yt.streams
    resolucoes = set()
    for stream in streams:
        if stream.resolution:
            resolucoes.add(stream.resolution)
    
    for i, resolucao in enumerate(resolucoes):
        print(f"{i+1}. Resolução: {resolucao}")
    
    # Selecionar a qualidade
    escolha = int(input("Selecione a resolução (digite o número): ")) - 1
    resolucao_escolhida = list(resolucoes)[escolha]
    
    # Baixar o stream de vídeo
    video_stream = yt.streams.filter(resolution=resolucao_escolhida, only_video=True).first()
    
    # Baixar o stream de áudio
    audio_stream = yt.streams.filter(only_audio=True).first()
    
    pasta_videos = os.getcwd() + os.sep + "videos"
    os.makedirs(pasta_videos, exist_ok=True)
    
    # Baixar o vídeo
    print("Baixando o vídeo...")
    video_file = video_stream.download(output_path=pasta_videos, filename="video")
    
    # Baixar o áudio
    print("Baixando o áudio...")
    audio_file = audio_stream.download(output_path=pasta_videos, filename="audio")
    
    # Mesclar o vídeo e o áudio
    print("Mesclando o vídeo e o áudio...")
    output_file = os.path.join(pasta_videos, f"{yt.video_id}.mp4")
    os.system(f"ffmpeg -i {video_file} -i {audio_file} -c:v copy -c:a aac {output_file}")
    
    # Remover os arquivos temporários
    os.remove(video_file)
    os.remove(audio_file)
    
    print(f"Vídeo baixado: {output_file}")

url = input("Insira o link do vídeo do YouTube: ")
download_video(url)