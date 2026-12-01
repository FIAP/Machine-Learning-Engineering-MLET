from __future__ import annotations

import os
import numpy as np
import pandas as pd


def main(n: int = 600) -> None:
    np.random.seed(42)

    # 5 segmentos clássicos
    segments = [
        # Low income, low spending
        {"age_mu": 45, "age_sd": 10, "income_mu": 25, "income_sd": 6, "spend_mu": 25, "spend_sd": 10, "p": 0.22},
        # Low income, high spending
        {"age_mu": 30, "age_sd": 8,  "income_mu": 30, "income_sd": 7, "spend_mu": 75, "spend_sd": 10, "p": 0.18},
        # High income, low spending
        {"age_mu": 42, "age_sd": 9,  "income_mu": 90, "income_sd": 10,"spend_mu": 20, "spend_sd": 10, "p": 0.18},
        # High income, high spending
        {"age_mu": 28, "age_sd": 7,  "income_mu": 95, "income_sd": 12,"spend_mu": 80, "spend_sd": 8,  "p": 0.20},
        # Mid income, mid spending
        {"age_mu": 35, "age_sd": 9,  "income_mu": 60, "income_sd": 10,"spend_mu": 55, "spend_sd": 12, "p": 0.22},
    ]

    counts = [int(s["p"] * n) for s in segments]
    counts[-1] = n - sum(counts[:-1])

    rows = []
    customer_id = 1
    for seg, c in zip(segments, counts):
        age = np.random.normal(seg["age_mu"], seg["age_sd"], size=c).clip(18, 70)
        income = np.random.normal(seg["income_mu"], seg["income_sd"], size=c).clip(10, 140)
        spend = np.random.normal(seg["spend_mu"], seg["spend_sd"], size=c).clip(1, 100)

        for i in range(c):
            rows.append({
                "CustomerID": customer_id,
                "Age": int(round(float(age[i]))),
                "Annual_Income_k$": round(float(income[i]), 2),
                "Spending_Score_1_100": int(round(float(spend[i]))),
            })
            customer_id += 1

    df = pd.DataFrame(rows).sample(frac=1.0, random_state=42).reset_index(drop=True)

    os.makedirs("data", exist_ok=True)
    out = os.path.join("data", "mall_customers.csv")
    df.to_csv(out, index=False, encoding="utf-8")

    print(f"Dataset gerado: {out}")
    print(df.head(10).to_string(index=False))


if __name__ == "__main__":
    main()