from flask import Flask, request, jsonify, abort
from datetime import datetime, date
import os

app = Flask(__name__)

USER_INFO = {}
WORKOUTS = {"Warm-up": [], "Workout": [], "Cool-down": []}
DAILY = {}

def now_iso():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status":"ok","time": now_iso()})

@app.route("/user", methods=["POST"])
def save_user():
    data = request.get_json() or {}
    required = ["name","regn_id","age","gender","height_cm","weight_kg"]
    for r in required:
        if r not in data:
            abort(400, f"missing {r}")
    try:
        age = int(data["age"])
        gender = data["gender"].upper()
        height = float(data["height_cm"])
        weight = float(data["weight_kg"])
    except Exception as e:
        abort(400, f"invalid numeric field: {e}")

    bmi = weight / ((height/100)**2)
    if gender == "M":
        bmr = 10*weight + 6.25*height - 5*age + 5
    else:
        bmr = 10*weight + 6.25*height - 5*age - 161

    USER_INFO.update({
        "name": data["name"],
        "regn_id": data["regn_id"],
        "age": age, "gender": gender,
        "height": height, "weight": weight, "bmi": round(bmi,2), "bmr": int(bmr)
    })
    return jsonify({"message":"user saved","user":USER_INFO})

@app.route("/workout", methods=["POST"])
def add_workout():
    data = request.get_json() or {}
    required = ["category","exercise","duration_min"]
    for r in required:
        if r not in data:
            abort(400, f"missing {r}")

    cat = data["category"]
    if cat not in WORKOUTS:
        abort(400, f"invalid category, valid: {list(WORKOUTS.keys())}")

    try:
        dur = int(data["duration_min"])
        if dur <= 0:
            raise ValueError("duration must be positive")
    except Exception as e:
        abort(400, f"invalid duration: {e}")

    entry = {
        "exercise": data["exercise"],
        "duration": dur,
        "timestamp": now_iso()
    }

    WORKOUTS[cat].append(entry)
    today = date.today().isoformat()
    if today not in DAILY:
        DAILY[today] = {k:[] for k in WORKOUTS.keys()}
    DAILY[today][cat].append(entry)
    return jsonify({"message":"workout added","entry":entry})

@app.route("/summary", methods=["GET"])
def summary():
    totals = {cat: sum(e["duration"] for e in entries) for cat,entries in WORKOUTS.items()}
    lifetime = sum(totals.values())
    return jsonify({"totals":totals, "lifetime_total": lifetime, "workouts": WORKOUTS})

@app.route("/workouts", methods=["GET"])
def list_workouts():
    return jsonify(WORKOUTS)

@app.route("/reset", methods=["POST"])
def reset():
    WORKOUTS.clear()
    WORKOUTS.update({"Warm-up": [], "Workout": [], "Cool-down": []})
    DAILY.clear()
    USER_INFO.clear()
    return jsonify({"message":"reset done"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
