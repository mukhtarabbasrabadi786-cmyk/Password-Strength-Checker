from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check-password', methods=['POST'])
def check_password():
    data = request.get_json()
    password = data.get('password', '')
    
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Kam se kam 8 characters ka use karein.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek Capital letter (A-Z) add karein.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek Small letter (a-z) add karein.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek Number (0-9) add karein.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>_]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek Special character (@, #, $, etc.) add karein.")

    if score <= 2:
        status = "Bahut Kamzor (Weak)"
        color = "#ff4d4d"
    elif score <= 4:
        status = "Theek-thaak hai (Medium)"
        color = "#ffa500"
    else:
        status = "Ekdum Mazboot (Strong)"
        color = "#2ecc71"

    return jsonify({
        "score": score,
        "status": status,
        "color": color,
        "feedback": feedback
    })

if __name__ == '__main__':
    app.run(debug=True)
    

