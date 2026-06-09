from google import genai
from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

# ===== YOUR GEMINI API KEY =====
import os
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

print("=== Chatbot ready at http://127.0.0.1:5000 ===")

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = data.get('question', '').strip()
    if not question:
        return jsonify({"answer": "Please ask a question!"})

    import time
    models_to_try = [
        "models/gemini-2.5-flash",
        "models/gemini-flash-latest",
        "models/gemini-2.0-flash"
    ]

    for model_name in models_to_try:
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=question
                )
                return jsonify({"answer": response.text})
            except Exception as e:
                error = str(e)
                if "429" in error or "503" in error:
                    time.sleep(2)
                    continue
                else:
                    break

    return jsonify({"answer": "ORION is resting! Gemini free quota reached (20/day). Try again tomorrow or upgrade your Gemini plan at aistudio.google.com ⏳"})
    try:
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=question
        )
        return jsonify({"answer": response.text})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"answer": f"Error: {str(e)}"})

if __name__ == '__main__':
    import os
port = int(os.environ.get("PORT", 5000))
app.run(host='0.0.0.0', port=port, debug=False)
