from __future__ import annotations

import os
from pathlib import Path

from gcs_io import get_oldest_blob, download_blob, upload_file, delete_blob
from processor import process_csv

GCS_BUCKET = os.environ["GCS_BUCKET"]
INPUT_PREFIX = os.environ.get("INPUT_PREFIX", "input/")
OUTPUT_PREFIX = os.environ.get("OUTPUT_PREFIX", "output/")
DELETE_INPUT = os.environ.get("DELETE_INPUT", "true").lower() == "true"

WORKDIR = "/tmp/work"
INPUT_DIR = os.path.join(WORKDIR, "input")
OUTPUT_DIR = os.path.join(WORKDIR, "output")


def build_output_blob_name(input_blob_name: str) -> str:
    filename = Path(input_blob_name).name
    stem = Path(filename).stem
    return f"{OUTPUT_PREFIX.rstrip('/')}/{stem}_processed.csv"


def main() -> None:
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    oldest_blob = get_oldest_blob(GCS_BUCKET, INPUT_PREFIX)

    if not oldest_blob:
        print("Nenhum arquivo encontrado no input. Encerrando o job.")
        return

    input_blob_name = oldest_blob.name
    local_input_file = os.path.join(INPUT_DIR, Path(input_blob_name).name)
    local_output_file = os.path.join(
        OUTPUT_DIR,
        f"{Path(input_blob_name).stem}_processed.csv"
    )
    output_blob_name = build_output_blob_name(input_blob_name)

    print(f"Arquivo selecionado: gs://{GCS_BUCKET}/{input_blob_name}")

    download_blob(GCS_BUCKET, input_blob_name, local_input_file)
    print(f"Arquivo baixado para {local_input_file}")

    process_csv(local_input_file, local_output_file)
    print(f"Arquivo processado em {local_output_file}")

    upload_file(GCS_BUCKET, output_blob_name, local_output_file)
    print(f"Resultado enviado para gs://{GCS_BUCKET}/{output_blob_name}")

    if DELETE_INPUT:
        delete_blob(GCS_BUCKET, input_blob_name)
        print(f"Input removido: gs://{GCS_BUCKET}/{input_blob_name}")


if __name__ == "__main__":
    main()