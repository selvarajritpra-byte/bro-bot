# app.py
from flask import Flask, request, render_template
from groq import Groq  # correct import

app = Flask(__name__)

# Replace with your actual Groq API key
API_KEY = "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"

# Initialize Groq client
client = Groq(api_key=API_KEY)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.form["message"]

    try:
        # Make a chat completion request
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",  # pick a model
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_input},
            ],
        )

        # Get the text output
        answer = response.choices[0].message.content

    except Exception as e:
        answer = f"Error: {e}"

    return {"answer": answer}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)