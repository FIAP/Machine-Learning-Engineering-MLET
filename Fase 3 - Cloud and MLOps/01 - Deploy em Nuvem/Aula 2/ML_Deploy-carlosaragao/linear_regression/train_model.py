from __future__ import annotations

import os
import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


def main() -> None:
    data_path = os.path.join("data", "salarios_devs.csv")
    if not os.path.exists(data_path):
        raise FileNotFoundError(
            f"Não encontrei {data_path}. Rode primeiro: python generate_data.py"
        )

    df = pd.read_csv(data_path)

    X = df[["ano"]]  # feature 2D
    y = df["salario_mensal_brl"]

    model = LinearRegression()
    model.fit(X, y)

    # Função linear: y = a*x + b
    a = float(model.coef_[0])
    b = float(model.intercept_)

    preds = model.predict(X)
    mae = mean_absolute_error(y, preds)
    r2 = r2_score(y, preds)

    print("\n=== Modelo treinado ===")
    print(f"Função linear: salario_mensal_brl = ({a:.4f}) * ano + ({b:.2f})")
    print(f"MAE (no treino): {mae:.2f} BRL")
    print(f"R²  (no treino): {r2:.4f}")

    os.makedirs("artifacts", exist_ok=True)
    out_model = os.path.join("artifacts", "linear_salary_model.joblib")
    joblib.dump(model, out_model)

    print(f"\nModelo salvo em: {out_model}")
    print("Próximo passo: python predict.py 2026")


if __name__ == "__main__":
    main()