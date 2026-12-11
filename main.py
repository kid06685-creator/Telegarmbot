import os
import requests
from flask import Flask, request

app = Flask(__name__)

BOT_TOKEN = "1337816082:AAHx5vPwf51S6h11WgWEDSuSaQrJp6DROoc"
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"


def set_reaction(chat_id, message_id, emoji="💖 "):
    url = f"{TELEGRAM_API}/setMessageReaction"
    payload = {
        "chat_id": chat_id,
        "message_id": message_id,
        "reaction": [{"type": "emoji", "emoji": emoji}],
        "is_big": False,
    }
    requests.post(url, json=payload, timeout=10)


@app.route("/", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        return "Bot server is running", 200

    data = request.get_json(silent=True) or {}
    message = data.get("message") or data.get("channel_post")

    if message:
        chat_id = message["chat"]["id"]
        message_id = message["message_id"]
        set_reaction(chat_id, message_id, emoji="❤️")

    return "OK", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
