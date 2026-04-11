# TESTES DE DESEMPENHO — MODELO DE CLASSIFICAÇÃO DE AVC

 
import os
import pandas as pd
import joblib
from sklearn.metrics import (
    recall_score,
    f1_score,
    precision_score,
    accuracy_score
    
)
from sklearn.model_selection import train_test_split

# DADOS DE TESTE

 
URL = "https://raw.githubusercontent.com/Fdbastiani/MVP---Qualidade-de-Software-Seguran-a-e-Sistemas-Inteligentes-/refs/heads/main/stroke-data.csv"
 
FEATURES = [
    "gender", "age", "hypertension", "heart_disease", "ever_married",
    "work_type", "Residence_type", "avg_glucose_level", "bmi", "smoking_status"
]
 
TARGET = "stroke"
 

 
def test_modelo_stroke():
    # Carregando o pipeline do modelo de AVC
    modelo = joblib.load(os.path.join(os.path.dirname(__file__), "MachineLearning", "model", "stroke_model.pkl"))
 
    # Carregando e preparando os dados
    df = pd.read_csv(URL)
    df = df.drop(columns=["id"])
    df["bmi"] = pd.to_numeric(df["bmi"], errors="coerce")
    df["smoking_status"] = df["smoking_status"].fillna("Unknown")
 
   # Amostra aleatória estratificada (20% do dataset, mantendo proporção das classes)
    _, df_sample = train_test_split(df, test_size=0.2, random_state=42, stratify=df[TARGET])

    X = df_sample[FEATURES]
    y = df_sample[TARGET]

    # Obtendo as predições
    preds = modelo.predict(X)
 
   
 
    # Calculando as métricas
    recall    = recall_score(y, preds, zero_division=0)
    f1        = f1_score(y, preds, zero_division=0)
    precision = precision_score(y, preds, zero_division=0)
    acuracia  = accuracy_score(y, preds)
 
    # Testando as métricas
    assert recall    >= 0.60
    assert f1        >= 0.20
    assert precision >= 0.10
    assert acuracia  >= 0.75
    