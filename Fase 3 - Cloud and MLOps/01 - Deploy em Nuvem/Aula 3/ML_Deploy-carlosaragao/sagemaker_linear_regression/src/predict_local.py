from pathlib import Path

import joblib
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "model.joblib"


def main():
    ano = float(input("Digite o ano de experiência: ").strip())

    model = joblib.load(MODEL_PATH)
    x_pred = pd.DataFrame({"ano": [ano]})

    pred = float(model.predict(x_pred)[0])

    print(f"Salário previsto: R$ {pred:.2f}")


if __name__ == "__main__":
    main()