import os
import threading
import asyncio
from flask import Flask, jsonify, request

app = Flask(__name__)

# যদি আপনার Telegram Bot Token থাকে, Environment Variable (BOT_TOKEN) থেকে নেবে
BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()


@app.route("/")
def home():
    return jsonify({
        "status": "ok",
        "service": "custom-sms",
        "bot_configured": bool(BOT_TOKEN)
    }), 200


@app.route("/health")
def health():
    return "OK", 200


@app.route("/send-sms", methods=["POST"])
def send_sms():
    data = request.get_json(silent=True) or {}
    to = data.get("to")
    message = data.get("message")

    if not to or not message:
        return jsonify({"error": "Both 'to' and 'message' are required."}), 400

    # এখানে আপনার SMS/API লজিক যুক্ত করুন
    return jsonify({
        "status": "queued",
        "to": to,
        "message": message
    }), 200


def _run_async_worker():
    """নিজস্ব থ্রেডে আলাদা event loop চালানোর নিরাপদ পদ্ধতি"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        # প্রয়োজন হলে এখানে async কাজ চালান
        loop.run_until_complete(asyncio.sleep(0.1))
    finally:
        loop.close()


if BOT_TOKEN:
    worker_thread = threading.Thread(target=_run_async_worker, daemon=True)
    worker_thread.start()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
