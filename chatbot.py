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

    # Try up to 3 times
    import time
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="models/gemini-2.5-flash",
                contents=question
            )
            return jsonify({"answer": response.text})
        except Exception as e:
            error = str(e)
            print(f"Attempt {attempt+1} failed: {error}")
            if "503" in error or "UNAVAILABLE" in error:
                time.sleep(2)  # Wait 2 seconds then retry
                continue
            else:
                return jsonify({"answer": f"Error: {error}"})

    return jsonify({"answer": "Gemini is very busy right now. Please wait 30 seconds and try again!"})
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