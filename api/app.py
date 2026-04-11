from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import joblib
import pandas as pd
import numpy as np
import os
import subprocess
import sys

app = Flask(__name__)
CORS(app)

# Banco de dados
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(basedir, "database", "stroke_predictions.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo do banco
class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    gender = db.Column(db.String(20))
    age = db.Column(db.Float)
    hypertension = db.Column(db.Integer)
    heart_disease = db.Column(db.Integer)
    ever_married = db.Column(db.String(10))
    work_type = db.Column(db.String(30))
    residence_type = db.Column(db.String(10))
    avg_glucose_level = db.Column(db.Float)
    bmi = db.Column(db.Float)
    smoking_status = db.Column(db.String(20))
    stroke_prediction = db.Column(db.Integer)
    stroke_probability = db.Column(db.Float)

# Carregar modelo
model = None
model_path = os.path.join(os.path.dirname(__file__), "MachineLearning", "model", "stroke_model.pkl")

if os.path.exists(model_path):
    model = joblib.load(model_path)
    print(" Modelo carregado!")
else:
    print(f" Modelo não encontrado: {model_path}")

# Executar o teste de desempenho antes de iniciar o servidor.
# Caso o modelo não atinja os requisitos mínimos, o servidor não será iniciado.

test_path = os.path.join(os.path.dirname(__file__), "test_stroke_model.py")
resultado = subprocess.run(["pytest", test_path, "-v"], capture_output=False)
if resultado.returncode != 0:
    print("\n Modelo reprovado nos testes. Servidor não iniciado.")
    sys.exit(1)
else:
    print("\n Modelo aprovado nos testes. Iniciando servidor...")

# Rotas
@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        required = ['gender', 'age', 'ever_married', 'work_type', 'residence_type', 'avg_glucose_level', 'smoking_status']
        for field in required:
            if field not in data or data[field] is None:
                return jsonify({'error': f'Campo obrigatório: {field}'}), 400
        
        df_input = pd.DataFrame([{
            'gender': data['gender'],
            'age': float(data['age']),
            'hypertension': int(data.get('hypertension', 0)),
            'heart_disease': int(data.get('heart_disease', 0)),
            'ever_married': data['ever_married'],
            'work_type': data['work_type'],
            'Residence_type': data['residence_type'],
            'avg_glucose_level': float(data['avg_glucose_level']),
            'bmi': float(data['bmi']) if data.get('bmi') else np.nan,
            'smoking_status': data['smoking_status']
        }])
        
        if model is not None:
            prediction = int(model.predict(df_input)[0])
            probability = float(model.predict_proba(df_input)[0][1]) if hasattr(model, 'predict_proba') else None
        else:
            prediction = 1 if (data['age'] > 65 or data.get('hypertension', 0) == 1 or 
                               data.get('heart_disease', 0) == 1 or data['avg_glucose_level'] > 180) else 0
            probability = 0.7 if prediction == 1 else 0.2
        
        new_prediction = Prediction(
            gender=data['gender'], age=float(data['age']),
            hypertension=int(data.get('hypertension', 0)),
            heart_disease=int(data.get('heart_disease', 0)),
            ever_married=data['ever_married'], work_type=data['work_type'],
            residence_type=data['residence_type'],
            avg_glucose_level=float(data['avg_glucose_level']),
            bmi=float(data['bmi']) if data.get('bmi') else None,
            smoking_status=data['smoking_status'],
            stroke_prediction=prediction, stroke_probability=probability
        )
        db.session.add(new_prediction)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'prediction': prediction,
            'probability': probability,
            'message': 'Alto risco de AVC' if prediction == 1 else 'Baixo risco de AVC',
            'id': new_prediction.id
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    predictions = Prediction.query.order_by(Prediction.created_at.desc()).limit(50).all()
    return jsonify({
        'success': True,
        'count': len(predictions),
        'predictions': [{'id': p.id, 'created_at': p.created_at.isoformat(), 'age': p.age, 'gender': p.gender, 'stroke_prediction': p.stroke_prediction} for p in predictions]
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'model_loaded': model is not None})

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)