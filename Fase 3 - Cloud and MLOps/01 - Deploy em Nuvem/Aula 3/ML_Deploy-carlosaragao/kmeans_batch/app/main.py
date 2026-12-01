import os
from pathlib import Path

from s3_io import get_oldest_object, download_file, upload_file, delete_file
from processor import process_csv

INPUT_BUCKET = os.environ["INPUT_BUCKET"]
INPUT_PREFIX = os.environ["INPUT_PREFIX"]
OUTPUT_BUCKET = os.environ["OUTPUT_BUCKET"]
OUTPUT_PREFIX = os.environ["OUTPUT_PREFIX"]


def build_output_key(input_key: str) -> str:
    filename = Path(input_key).name
    stem = Path(filename).stem
    return f"{OUTPUT_PREFIX.rstrip('/')}/{stem}_processed.csv"


def main():
    oldest = get_oldest_object(INPUT_BUCKET, INPUT_PREFIX)

    if not oldest:
        print("Nenhum arquivo encontrado no input. Encerrando.")
        return

    input_key = oldest["Key"]
    input_local = f"/tmp/{Path(input_key).name}"
    output_local = f"/tmp/{Path(input_key).stem}_processed.csv"
    output_key = build_output_key(input_key)

    print(f"Processando s3://{INPUT_BUCKET}/{input_key}")

    download_file(INPUT_BUCKET, input_key, input_local)
    process_csv(input_local, output_local)
    upload_file(output_local, OUTPUT_BUCKET, output_key)
    delete_file(INPUT_BUCKET, input_key)

    print(f"Saída: s3://{OUTPUT_BUCKET}/{output_key}")
    print(f"Input removido: s3://{INPUT_BUCKET}/{input_key}")


if __name__ == "__main__":
    main()