import os
import time
import json
import feedparser
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

# ADICIONE QUANTOS CANAIS QUISER
CHANNELS = {
    "Investidor Sardinha": "https://www.youtube.com/feeds/videos.xml?channel_id=UCM3vJxmuJJkk1r0yzFI9eZg"
}

ARQUIVO_ESTADO = "ultimo_video.json"


def carregar_estado():
    if os.path.exists(ARQUIVO_ESTADO):
        try:
            with open(ARQUIVO_ESTADO, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}


def salvar_estado(estado):
    with open(ARQUIVO_ESTADO, "w") as f:
        json.dump(estado, f)


def enviar_mensagem(texto):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": texto,
            "disable_web_page_preview": False
        },
        timeout=30
    )


estado = carregar_estado()

print("Monitor iniciado...")

while True:
    try:

        for nome_canal, feed_url in CHANNELS.items():

            feed = feedparser.parse(feed_url)

            if not feed.entries:
                print(f"[{nome_canal}] Nenhum vídeo encontrado")
                continue

            video = feed.entries[0]

            video_id = video.link

            if nome_canal not in estado:
                estado[nome_canal] = video_id
                salvar_estado(estado)
                print(f"[{nome_canal}] Vídeo inicial registrado")
                continue

            if estado[nome_canal] != video_id:

                mensagem = (
                    f"📺 NOVO VÍDEO\n\n"
                    f"🎯 Canal: {nome_canal}\n\n"
                    f"📝 Título:\n{video.title}\n\n"
                    f"🔗 Link:\n{video.link}"
                )

                enviar_mensagem(mensagem)

                estado[nome_canal] = video_id
                salvar_estado(estado)

                print(f"[{nome_canal}] Novo vídeo enviado")

        time.sleep(300)

    except Exception as e:
        print("ERRO:", e)
        time.sleep(60)
