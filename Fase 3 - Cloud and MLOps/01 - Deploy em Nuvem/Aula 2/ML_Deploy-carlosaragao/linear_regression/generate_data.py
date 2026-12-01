from __future__ import annotations

import os
import numpy as np
import pandas as pd


def main() -> None:
    np.random.seed(42)

    # Anos "dos últimos anos" (ajuste se quiser)
    years = np.arange(2016, 2026)  # 2016..2025

    # Tendência fictícia: salário base cresce de forma quase linear
    # Vamos simular algo como: salary ≈ a*year + b + ruido
    # Exemplo: 2016 ~ 6000, 2025 ~ 13000 (valores ilustrativos)
    base_2016 = 6000
    base_2025 = 13000
    a = (base_2025 - base_2016) / (2025 - 2016)  # crescimento anual médio
    b = base_2016 - a * 2016

    # Ruído e alguns choques (ex.: mercado/inflação)
    noise = np.random.normal(loc=0.0, scale=450.0, size=len(years))
    shock = np.array([0, 150, -200, 250, 600, 900, 300, -100, 200, 0])  # 2016..2025

    salaries = a * years + b + noise + shock
    salaries = np.clip(salaries, 3500, None)  # evita valores absurdos

    df = pd.DataFrame({
        "ano": years,
        "salario_mensal_brl": np.round(salaries, 2),
        # Colunas extras úteis para storytelling (não usadas no modelo linear simples)
        "observacao": [
            "mercado estável",
            "aquecimento leve",
            "ajuste/correção",
            "demanda subindo",
            "expansão",
            "pico de contratação",
            "normalização",
            "retração leve",
            "retomada",
            "estabilização"
        ]
    })

    os.makedirs("data", exist_ok=True)
    out_path = os.path.join("data", "salarios_devs.csv")
    df.to_csv(out_path, index=False, encoding="utf-8")
    print(f"CSV gerado em: {out_path}")
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()