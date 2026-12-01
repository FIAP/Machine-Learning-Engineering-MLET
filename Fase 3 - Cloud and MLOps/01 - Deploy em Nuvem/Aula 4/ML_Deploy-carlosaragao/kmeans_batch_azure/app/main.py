import os
from pathlib import Path

from blob_io import get_oldest_blob, download_blob, upload_blob, delete_blob
from processor import process_csv

AZURE_STORAGE_CONNECTION_STRING = os.environ["AZURE_STORAGE_CONNECTION_STRING"]
BLOB_CONTAINER_NAME = os.environ["BLOB_CONTAINER_NAME"]
INPUT_PREFIX = os.environ["INPUT_PREFIX"]
OUTPUT_PREFIX = os.environ["OUTPUT_PREFIX"]


def build_output_blob_name(input_blob_name: str) -> str:
    filename = Path(input_blob_name).name
    stem = Path(filename).stem
    return f"{OUTPUT_PREFIX.rstrip('/')}/{stem}_processed.csv"


def main():
    oldest = get_oldest_blob(
        connection_string=AZURE_STORAGE_CONNECTION_STRING,
        container_name=BLOB_CONTAINER_NAME,
        prefix=INPUT_PREFIX
    )

    if not oldest:
        print("Nenhum blob encontrado no input. Encerrando.")
        return

    input_blob_name = oldest["name"]
    input_local = f"/tmp/{Path(input_blob_name).name}"
    output_local = f"/tmp/{Path(input_blob_name).stem}_processed.csv"
    output_blob_name = build_output_blob_name(input_blob_name)

    print(f"Blob selecionado: {input_blob_name}")

    download_blob(
        connection_string=AZURE_STORAGE_CONNECTION_STRING,
        container_name=BLOB_CONTAINER_NAME,
        blob_name=input_blob_name,
        local_path=input_local
    )
    print(f"Blob baixado para {input_local}")

    process_csv(input_local, output_local)
    print(f"Arquivo processado em {output_local}")

    upload_blob(
        connection_string=AZURE_STORAGE_CONNECTION_STRING,
        container_name=BLOB_CONTAINER_NAME,
        blob_name=output_blob_name,
        local_path=output_local
    )
    print(f"Resultado enviado para {output_blob_name}")

    delete_blob(
        connection_string=AZURE_STORAGE_CONNECTION_STRING,
        container_name=BLOB_CONTAINER_NAME,
        blob_name=input_blob_name
    )
    print(f"Blob removido do input: {input_blob_name}")


if __name__ == "__main__":
    main()