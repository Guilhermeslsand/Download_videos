import os
import time
import urllib.request
import yt_dlp
import instaloader
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

# Obtém o caminho da pasta onde está o script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def baixar_youtube(url: str, nome_arquivo: str = "video_youtube.%(ext)s"):
    """Baixa vídeo do YouTube com yt_dlp"""
    print(f"[YouTube] Baixando vídeo de: {url}")

    ydl_opts = {
        'format': 'best',
        'outtmpl': os.path.join(SCRIPT_DIR, nome_arquivo),
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print("[YouTube] Download finalizado!\n")


def baixar_instagram(url: str, pasta_destino: str = "instagram_downloads"):
    """Baixa post/reel do Instagram"""
    print(f"[Instagram] Baixando conteúdo de: {url}")

    L = instaloader.Instaloader(
        dirname_pattern=os.path.join(SCRIPT_DIR, pasta_destino)
    )

    try:
        shortcode = url.strip("/").split("/")[-1]
        post = instaloader.Post.from_shortcode(L.context, shortcode)
        L.download_post(post, target=post.owner_username)
        print("[Instagram] Download finalizado!\n")
    except Exception as e:
        print(f"[Instagram] Erro: {e}\n")


def baixar_pinterest(url: str, nome_arquivo: str = "video_pinterest.mp4", headless: bool = False):
    """Baixa vídeo de um pin do Pinterest com Selenium"""
    print(f"[Pinterest] Acessando: {url}")

    options = Options()
    options.headless = headless

    driver = webdriver.Firefox(options=options)
    driver.get(url)

    time.sleep(5)  # Aguarda o carregamento do vídeo

    videos = driver.find_elements("tag name", "video")

    if not videos:
        print("[Pinterest] Nenhum vídeo encontrado.")
    else:
        for i, video in enumerate(videos):
            src = video.get_attribute("src")
            if src:
                caminho_destino = os.path.join(SCRIPT_DIR, nome_arquivo)
                urllib.request.urlretrieve(src, caminho_destino)
                print(f"[Pinterest] Vídeo salvo em: {caminho_destino}")
            else:
                print(f"[Pinterest] Elemento <video> sem src.")

    driver.quit()
    print("[Pinterest] Finalizado!\n")

# Baixar vídeo do YouTube
#baixar_youtube("https://www.youtube.com/watch?v=HqFVdz9GpwE&list=RDHqFVdz9GpwE&start_radio=1", "me, mylself and i.mp4")


# Baixar reel/post do Instagram
#baixar_instagram("https://www.instagram.com/reel/EXEMPLO/")

# Baixar vídeo do Pinterest
#baixar_pinterest("https://www.pinterest.com/pin/EXEMPLO/", "meu_pin.mp4")
