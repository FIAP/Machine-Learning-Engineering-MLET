from datetime import datetime, timezone
from typing import Optional

from azure.storage.blob import BlobServiceClient


def get_container_client(connection_string: str, container_name: str):
    service = BlobServiceClient.from_connection_string(connection_string)
    return service.get_container_client(container_name)


def get_oldest_blob(connection_string: str, container_name: str, prefix: str) -> Optional[dict]:
    container_client = get_container_client(connection_string, container_name)

    blobs = []
    for blob in container_client.list_blobs(name_starts_with=prefix):
        name = blob.name

        # ignora "pastas"
        if name.endswith("/"):
            continue

        blobs.append({
            "name": name,
            "last_modified": blob.last_modified
        })

    if not blobs:
        return None

    blobs.sort(key=lambda x: x["last_modified"] or datetime.now(timezone.utc))
    return blobs[0]


def download_blob(connection_string: str, container_name: str, blob_name: str, local_path: str) -> None:
    container_client = get_container_client(connection_string, container_name)
    blob_client = container_client.get_blob_client(blob_name)

    with open(local_path, "wb") as f:
        download_stream = blob_client.download_blob()
        f.write(download_stream.readall())


def upload_blob(connection_string: str, container_name: str, blob_name: str, local_path: str) -> None:
    container_client = get_container_client(connection_string, container_name)
    blob_client = container_client.get_blob_client(blob_name)

    with open(local_path, "rb") as data:
        blob_client.upload_blob(data, overwrite=True)


def delete_blob(connection_string: str, container_name: str, blob_name: str) -> None:
    container_client = get_container_client(connection_string, container_name)
    blob_client = container_client.get_blob_client(blob_name)
    blob_client.delete_blob()