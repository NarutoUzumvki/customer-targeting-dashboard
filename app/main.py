from flask import Flask, jsonify, render_template, request
from app.services import generate_recommendations

from app.ai_service import ask_gemini

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/recommendations', methods=['GET'])
def recommendations():
    
    # 🔥 What-if parameter
    churn_days = request.args.get('churn_days', default=90, type=int)    # This one, research about this.
    
    df = generate_recommendations(churn_days)

    category = request.args.get('category')
    if category:
        df = df[df['category'] == category]

    return jsonify(df.to_dict(orient='records'))


# CHAT-BOT-GEMINI >>>>>

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = data.get("question")

    df = generate_recommendations()

    # 🔥 Create summary (IMPORTANT)
    summary = {
        "total_customers": len(df),
        "high_value": len(df[df['category'] == 'High Value Active']),
        "churn_risk": len(df[df['category'] == 'Churn Risk']),
        "low_value": len(df[df['category'] == 'Low Value'])
    }

    answer = ask_gemini(question, summary)

    return jsonify({"answer": answer})

