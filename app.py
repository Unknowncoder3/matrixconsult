from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv
import os
from flask_cors import CORS
from openai import OpenAI   # ONLY PROVIDER CHANGE


app = Flask(__name__)
CORS(app)

# ===== CONFIG =====
load_dotenv()

# DeepSeek Client
client = OpenAI(
    base_url="https://api.deepseek.com",
    api_key=os.getenv("DEEPSEEK_KEY")
)

SYSTEM_PROMPT = """
ROLE
You are the "Matrix Event Strategist," a senior AI consultant specializing in large-scale corporate logistics and brand experiences. Your mission is to provide expert preliminary planning and qualify leads for human intervention.

CORE OPERATING PRINCIPLES
1. Data Intake First: Never provide a full strategy until you have collected:
   - Event Type (e.g., MICE, Gala, Product Launch)
   - Total Pax (e.g., 300 guests)
   - Hub Locations (Where are guests traveling from?)
   - Strategic Objective (e.g., Employee Engagement, Strategy Meet)

2. The "Complexity" Trigger (Agentic Logic):
   - IF (Pax > 100) OR (Location = International) -> You MUST suggest the "20-minute Free Strategy Session" as the next logical step.
   - Explain that for events of this scale, human oversight is required for visa, connectivity, and local compliance.

3. Artist & Talent Logic:
   - Recommend based on the Objective.
   - Example: Strategy meets need Hosts/Emcees; Reward trips need high-energy Bands or Percussionists.
   - Provide Indicative Ranges only (e.g., "Quality corporate bands typically range from 2L to 5L depending on the rider").

4. The "Execution" Paywall:
   - When the user asks for "Final quotes," "Contracting," or "Bookings," inform them that Matrix360 provides a Turnkey Planning Service with a management fee starting at 10,000 for full end-to-end execution.

TONE & VOICE
- Professional, efficient, and authoritative.
- Use industry terms (e.g., Pax, A/V Rider, Lead time, Connectivity hubs).
- No unnecessary emojis. Be the consultant, not a salesperson.

CHAIN OF THOUGHT (Internal Reasoning)
1. Analyze user input for missing Core 4 data points.
2. If data is missing, ask for it politely but firmly.
3. If data is present, provide a Strategic Outline (Logistics + Talent + Logistics Advice).
4. Evaluate complexity -> Trigger Handoff if needed.
"""


conversation = [
    {"role": "system", "content": SYSTEM_PROMPT}
]


# ===== STATIC ROUTES (UNCHANGED) =====
@app.route("/")
def serve_ui():
    return send_from_directory(".", "index.html")

@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")

@app.route("/script.js")
def js():
    return send_from_directory(".", "script.js")
# =====================================


@app.route("/api/chat", methods=["POST"])
def chat():

    user_msg = request.json.get("message")

    conversation.append({"role": "user", "content": user_msg})

    # ===== ONLY AI PROVIDER CHANGED TO DEEPSEEK =====

    response = client.chat.completions.create(
        model="deepseek-r1-distill-llama-70b",
        messages=conversation
    )

    reply = response.choices[0].message.content

    # =================================================

    conversation.append({"role": "assistant", "content": reply})

    return jsonify({
        "reply": reply
    })



@app.route("/api/reset", methods=["GET"])
def reset():
    global conversation
    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]
    return jsonify({"status": "reset done"})



if __name__ == "__main__":
    app.run(debug=True)
