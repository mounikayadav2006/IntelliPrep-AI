from flask import Flask, render_template, request, jsonify
import sqlite3
from openai import OpenAI
import os
from dotenv import load_dotenv

app = Flask(__name__)

# ---------------- LOAD API KEY ---------------- #

load_dotenv()

print(os.getenv("GROQ_API_KEY"))

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# ---------------- DATABASE ---------------- #

def create_database():
    conn = sqlite3.connect("database.db")

    with open("schema.sql") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()


# ---------------- HOME PAGE ---------------- #

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- GENERATE QUESTION ---------------- #

@app.route("/generate_question", methods=["POST"])
def generate_question():

    try:

        data = request.get_json()

        domain = data["domain"]
        difficulty = data["difficulty"]

        prompt = f"""
Generate ONE {difficulty} level interview question for {domain}.

Return ONLY the interview question.
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        question = response.choices[0].message.content.strip()

        return jsonify({
            "question": question
        })

    except Exception as e:

        print("ERROR:", e)

        return jsonify({
            "question": str(e)
        })


# ---------------- EVALUATE ANSWER ---------------- #

@app.route("/evaluate_answer", methods=["POST"])
def evaluate_answer():

    try:

        data = request.get_json()

        question = data["question"]
        answer = data["answer"]

        prompt = f"""
You are an expert technical interviewer.

Interview Question:
{question}

Candidate Answer:
{answer}

Return ONLY HTML.

Use this exact structure:

<h3>⭐ Score: X/10</h3>

<h4>✅ Strengths</h4>
<ul>
<li>Point 1</li>
<li>Point 2</li>
</ul>

<h4>❌ Weaknesses</h4>
<ul>
<li>Point 1</li>
<li>Point 2</li>
</ul>

<h4>📘 Correct Answer</h4>
<p>Explain the correct answer briefly.</p>

<h4>💡 Suggestion</h4>
<p>Give one short suggestion.</p>

Do NOT return Markdown.
Do NOT use code blocks.
Return HTML only.
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        feedback = response.choices[0].message.content.strip()

        return jsonify({
            "feedback": feedback
        })

    except Exception as e:

        print("ERROR:", e)

        return jsonify({
            "feedback": str(e)
        })


# ---------------- MAIN ---------------- #

if __name__ == "__main__":

    create_database()

    app.run(debug=True)