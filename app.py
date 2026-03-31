from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample schemes data
schemes = [
    {
        "name": "PM Kisan",
        "desc": "₹6000/year for farmers",
        "category": "Farmer",
        "income": 200000,
        "ageMin": 18,
        "ageMax": 65,
        "occupation": "farmer"
    },
    {
        "name": "Ujjwala Yojana",
        "desc": "Free LPG for women",
        "category": "Women",
        "income": 100000,
        "ageMin": 18,
        "ageMax": 60,
        "occupation": "any"
    },
    {
        "name": "Ayushman Bharat",
        "desc": "₹5 lakh health insurance",
        "category": "General",
        "income": 150000,
        "ageMin": 0,
        "ageMax": 100,
        "occupation": "any"
    }
]


@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()

    age = int(data["age"])
    income = int(data["income"])
    category = data["category"]
    occupation = data["occupation"]

    results = []

    for s in schemes:
        if not (s["ageMin"] <= age <= s["ageMax"]):
            continue
        if income > s["income"]:
            continue
        if s["category"] != "General" and s["category"] != category:
            continue
        if s["occupation"] != "any" and s["occupation"] != occupation:
            continue

        results.append(s)

    return jsonify(results)


@app.route("/chat", methods=["POST"])
def chat():
    msg = request.get_json()["message"].lower()

    if "farmer" in msg:
        reply = "PM Kisan gives ₹6000 per year."
    elif "health" in msg:
        reply = "Ayushman Bharat gives ₹5 lakh health coverage."
    elif "women" in msg:
        reply = "Ujjwala Yojana provides free LPG connection."
    else:
        reply = "Ask about farmers, health, or women schemes."

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
