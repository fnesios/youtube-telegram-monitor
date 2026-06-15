import os
import time
import feedparser
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

CHANNELS = [
    "https://www.youtube.com/feeds/videos.xml?channel_id=UCM3vJxmuJJkk1r0yzFI9eZg"
]

ultimo_video = None

while True:
    try:
        for canal in CHANNELS:
            feed = feedparser.parse(canal)

            if len(feed.entries) > 0:
                video = feed.entries[0]

                if ultimo_video != video.link:
                    ultimo_video = video.link

                    mensagem = (
                        f"🎥 Novo vídeo publicado\n\n"
                        f"Título: {video.title}\n\n"
                        f"Link: {video.link}"
                    )

                    requests.get(
                        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                        params={
                            "chat_id": CHAT_ID,
                            "text": mensagem
                        }
                    )

        time.sleep(300)

    except Exception as e:
        print(e)
        time.sleep(60)
