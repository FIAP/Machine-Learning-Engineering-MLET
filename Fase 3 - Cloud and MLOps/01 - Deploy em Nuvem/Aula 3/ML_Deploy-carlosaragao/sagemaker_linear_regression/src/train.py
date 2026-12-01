from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "salarios_devs.csv"
MODEL_DIR = BASE_DIR / "model"
MODEL_PATH = MODEL_DIR / "model.joblib"


def main():
    df = pd.read_csv(DATA_PATH)

    x = df[["ano"]]
    y = df["salario_mensal_brl"]

    model = LinearRegression()
    model.fit(x, y)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print(f"Modelo salvo em: {MODEL_PATH}")


if __name__ == "__main__":
    main()