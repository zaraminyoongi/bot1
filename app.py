from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import json
import os

app = Flask(__name__)

# ---------- SAFE FILE PATH ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "business.json")


def load_data():
    # Extra safety: check file exists
    if not os.path.exists(DATA_FILE):
        return None
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# ---------- ROUTE ----------
@app.route("/", methods=["GET", "POST"])
def bot():

    # Render / browser health check
    if request.method == "GET":
        return "Bot is running", 200

    incoming_msg = request.values.get("Body")
    if not incoming_msg:
        return "OK", 200

    data = load_data()
    if not data:
        return "Business data missing", 200

    msg = incoming_msg.lower()

    if "timing" in msg:
        reply = f"We are open from {data['timings']} ⏰"

    elif "haircut" in msg:
        reply = f"Haircut price is {data['services'].get('haircut', 'Not available')} 💇‍♂️"

    elif "facial" in msg:
        reply = f"Facial price is {data['services'].get('facial', 'Not available')} 💆‍♀️"

    elif "contact" in msg:
        reply = f"Contact us at {data['contact']} 📞"

    else:
        reply = (
            f"Hi 👋 Welcome to {data['name']}\n\n"
            "You can ask about:\n"
            "- Timings\n"
            "- Haircut price\n"
            "- Facial price\n"
            "- Contact details"
        )

    resp = MessagingResponse()
    resp.message(reply)
    return str(resp)


# ---------- RENDER ENTRY POINT ----------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)



