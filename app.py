
import os
import re

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


WHATSAPP_NUMBER = os.environ.get("WHATSAPP_NUMBER", "910000000000")

RULES = [
    (r"time|timing|batch|morning|evening|slot|when",
     "We have 3 live batches on Zoom, Monday to Friday:\n"
     "🌅 Morning: 6:00 AM – 7:00 AM\n🌇 Evening: 6:00 PM – 7:00 PM\n"
     "🔥 Weight Loss Yoga: 7:30 AM – 8:30 AM"),
    (r"fee|price|cost|charge|rate|paise|rupee|₹|how much",
     "Our fees are simple:\n💰 Monthly: ₹599\n⭐ 3 Months: ₹1,599 (best value)\nNo hidden charges."),
    (r"demo|free|trial|try",
     "Yes! You get a 3-day free demo class. Message us on WhatsApp to book your spot."),
    (r"day|monday|friday|week|saturday|sunday",
     "Classes are live every Monday to Friday. Saturday and Sunday are rest days."),
    (r"begin|new|first|never|start|experience",
     "Absolutely, beginners are most welcome! Every pose is taught step by step."),
    (r"health|injur|pain|bp|sugar|diabet|thyroid|pregnan|surgery|doctor|medical|back",
     "Please tell your trainer about any injury or health condition before joining. "
     "Yoga is for wellness and is not a substitute for medical treatment."),
    (r"record|miss",
     "No problem! If you miss a class, you will get the recording and can practise anytime."),
    (r"zoom|online|need|mat|equipment|device|phone|laptop",
     "Classes are online on Zoom. You only need a phone or laptop with internet, and a yoga mat."),
    (r"weight|fat|lose|slim|belly",
     "Our Weight Loss Yoga batch (7:30 AM – 8:30 AM) uses power yoga and fat-burn routines."),
    (r"stress|anxiety|sleep|calm|mind|tension",
     "Our Evening Batch focuses on stress relief, flexibility and meditation."),
    (r"\bhi+\b|hello|hey|namaste",
     "Namaste! 🙏 How can I help you? You can ask about timings, fees, or the free demo."),
]
RULES = [(re.compile(p), r) for p, r in RULES]
FALLBACK = "I am not sure about that one. Our team will be happy to help you directly."


@app.route("/")
def home():
    return render_template("index.html", whatsapp_number=WHATSAPP_NUMBER)


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", ""))[:300].lower()
    for pattern, reply in RULES:
        if pattern.search(message):
            return jsonify(reply=reply, whatsapp=bool(re.search(r"demo|book", message)))
    return jsonify(reply=FALLBACK, whatsapp=True)


if __name__ == "__main__":
    app.run(debug=True)
