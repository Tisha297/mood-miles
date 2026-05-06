from flask import Flask, request, jsonify
from flask_cors import CORS
from textblob import TextBlob
import random

app = Flask(__name__)
CORS(app)

data = {
    "chill": {
        "low": [
            {
                "place": "Pondicherry",
                "image": "https://images.unsplash.com/photo-1587474260584-136574528ed5",
                "flight": "₹2000",
                "hotel": "₹1200/night",
                "description": "Relaxed beach town",
                "cost": "₹5000",
                "reason": "Perfect for chilling"
            }
        ]
    },
    "sad": {
        "low": [
            {
                "place": "Ooty",
                "image": "https://images.unsplash.com/photo-1597074866923-dc0589150358",
                "flight": "₹3000",
                "hotel": "₹1000/night",
                "description": "Peaceful hill station",
                "cost": "₹5000",
                "reason": "Calm environment heals emotions"
            }
        ]
    },
    "romantic": {
        "medium": [
            {
                "place": "Goa",
                "image": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",
                "flight": "₹6000",
                "hotel": "₹3000/night",
                "description": "Romantic beaches",
                "cost": "₹12000",
                "reason": "Perfect for couples"
            }
        ]
    },
    "adventurous": {
        "medium": [
            {
                "place": "Manali",
                "image": "https://images.unsplash.com/photo-1501785888041-af3ef285b470",
                "flight": "₹7000",
                "hotel": "₹2500/night",
                "description": "Adventure sports hub",
                "cost": "₹15000",
                "reason": "Thrill and excitement"
            }
        ]
    },
    "happy": {
        "medium": [
            {
                "place": "Mumbai",
                "image": "https://images.unsplash.com/photo-1567157577867-05ccb1388e66",
                "flight": "₹5000",
                "hotel": "₹3000/night",
                "description": "Vibrant city life",
                "cost": "₹12000",
                "reason": "Matches your energy"
            }
        ]
    }
}

def detect_mood(text):
    if not text:
        return "chill"

    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0.5:
        return "happy"
    elif polarity < -0.5:
        return "sad"
    elif "love" in text:
        return "romantic"
    elif "adventure" in text:
        return "adventurous"
    elif "stress" in text:
        return "stressed"
    return "chill"

@app.route("/recommend", methods=["POST"])
def recommend():
    req = request.json

    mood = req.get("mood")
    budget = req.get("budget")
    text = req.get("text")

    if not mood:
        mood = detect_mood(text)

    places = data.get(mood, {}).get(budget)

    if not places:
        places = data.get("chill", {}).get("low")

    return jsonify({"places": random.sample(places, min(len(places), 3))})

if __name__ == "__main__":
    app.run(debug=True)