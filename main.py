import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "my-secret-path")

if not BOT_TOKEN:
    raise RuntimeError("Set BOT_TOKEN as env secret in Koyeb")

@app.route('/', methods=['GET'])
def index():
    return "Bot on Koyeb — OK"

@app.route(f'/{WEBHOOK_SECRET}', methods=['POST'])
def webhook():
    update = request.get_json(force=True)
    if not update:
        return jsonify({"ok": False}), 400

    # простая обработка команды /start
    message = update.get("message") or {}
    text = message.get("text", "")
    chat_id = message.get("chat", {}).get("id")

    if chat_id and text:
        if text.startswith("/start"):
            requests.post(
                f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                json={"chat_id": chat_id, "text": "🔥 Я живу на Koyeb 24/7!"}
            )
    return jsonify({"ok": True})
