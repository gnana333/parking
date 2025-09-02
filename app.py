import os
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-123')

# Store parking slot states
slot_states = {"slot1": 0, "slot2": 0, "slot3": 0}

@app.route("/")
def index():
    return render_template("index.html", slots=slot_states)

@app.route("/update", methods=["POST"])
def update():
    global slot_states
    data = request.json
    slot_states.update(data)
    print("Updated:", slot_states)
    return jsonify({"status": "success", "data": slot_states})

@app.route("/status")
def status():
    return jsonify(slot_states)

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(host=os.environ.get('HOST', '0.0.0.0'), 
            port=port, 
            debug=os.environ.get('FLASK_ENV') == 'development')
