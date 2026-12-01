from __future__ import annotations

import os
import joblib
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


FEATURES = ["Age", "Annual_Income_k$", "Spending_Score_1_100"]


def main(k: int = 5) -> None:
    data_path = os.path.join("data", "mall_customers.csv")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Não encontrei {data_path}. Rode: python generate_data.py")

    df = pd.read_csv(data_path)

    X = df[FEATURES].copy()

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = KMeans(n_clusters=k, random_state=42, n_init="auto")
    labels = model.fit_predict(X_scaled)

    df_out = df.copy()
    df_out["cluster"] = labels

    # Sumário por cluster (médias e tamanho)
    summary = df_out.groupby("cluster")[FEATURES].mean().round(2).reset_index()
    summary["cluster_size"] = df_out.groupby("cluster").size().values

    os.makedirs("artifacts", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    joblib.dump(model, os.path.join("artifacts", "kmeans_model.joblib"))
    joblib.dump(scaler, os.path.join("artifacts", "scaler.joblib"))

    df_out.to_csv(os.path.join("outputs", "labeled_customers.csv"), index=False, encoding="utf-8")
    summary.to_csv(os.path.join("outputs", "cluster_summary.csv"), index=False, encoding="utf-8")

    print("\n=== Batch job concluído ===")
    print(f"KMeans treinado com k={k}")
    print("Artefatos: artifacts/kmeans_model.joblib, artifacts/scaler.joblib")
    print("Outputs: outputs/labeled_customers.csv, outputs/cluster_summary.csv\n")
    print("Cluster summary (preview):")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()