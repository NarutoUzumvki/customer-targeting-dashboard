from flask import Flask, jsonify, render_template, request
from app.services import generate_recommendations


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

