import os
import joblib
import pandas as pd

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "model", "kmeans_model.joblib")
model = joblib.load(MODEL_PATH)

# Ajuste estas colunas para as features reais usadas no treino
FEATURE_COLUMNS = ["Age", "Annual_Income_k$", "Spending_Score_1_100"]


def process_csv(input_path: str, output_path: str) -> None:
    df = pd.read_csv(input_path)

    missing = [col for col in FEATURE_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Colunas ausentes no CSV: {missing}")

    df["cluster"] = model.predict(df[FEATURE_COLUMNS])
    df.to_csv(output_path, index=False)