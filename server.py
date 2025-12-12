from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# --- GAME STATE ---
# This holds the data for your dashboard
state = {
    "phase": "Crisis Mode",     # Crisis -> Recovery -> Growth
    "energy_level": 15,         # 0 to 100
    "streak_days": 0,
    "last_message": "..."
}

@app.route('/status', methods=['GET'])
def get_status():
    return jsonify(state)

# --- WIZARD OF OZ CONTROLS ---
# You (the presenter) click these hidden buttons to change the story

@app.route('/set/crisis', methods=['POST'])
def set_crisis():
    state.update({
        "phase": "⚠️ CRISIS", 
        "energy_level": 15, 
        "streak_days": 0,
        "last_message": "System Overload. Rest Required."
    })
    return jsonify({"msg": "Crisis Set"})

@app.route('/set/recovery', methods=['POST'])
def set_recovery():
    state.update({
        "phase": "🌱 RECOVERY", 
        "energy_level": 45, 
        "streak_days": 12,
        "last_message": "Stabilizing. Small wins detected."
    })
    return jsonify({"msg": "Recovery Set"})

@app.route('/set/growth', methods=['POST'])
def set_growth():
    state.update({
        "phase": "🚀 GROWTH", 
        "energy_level": 92, 
        "streak_days": 45,
        "last_message": "Ready for Senior Engineer Role."
    })
    return jsonify({"msg": "Growth Set"})

if __name__ == '__main__':
    print("🌿 Willow Backend Running on Port 5000...")
    app.run(port=5000)