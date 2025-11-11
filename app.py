from flask import Flask, render_template, request
from transformers import pipeline

# Initialize Flask app
app = Flask(__name__)

# Load GPT-2 model
generator = pipeline("text-generation", model="gpt2")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    prompt = request.form["prompt"]
    result = generator(prompt, max_length=100, num_return_sequences=1)
    output = result[0]["generated_text"]
    return render_template("index.html", prompt=prompt, output=output)

if __name__ == "__main__":
    app.run(debug=True)
