from __future__ import annotations

from google.cloud import storage


def get_storage_client() -> storage.Client:
    return storage.Client()


def get_oldest_blob(bucket_name: str, prefix: str):
    client = get_storage_client()
    blobs = list(client.list_blobs(bucket_name, prefix=prefix))

    blobs = [b for b in blobs if not b.name.endswith("/")]
    if not blobs:
        return None

    blobs.sort(key=lambda b: b.time_created)
    return blobs[0]


def download_blob(bucket_name: str, blob_name: str, local_path: str) -> None:
    client = get_storage_client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    blob.download_to_filename(local_path)


def upload_file(bucket_name: str, destination_blob_name: str, local_path: str) -> None:
    client = get_storage_client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(destination_blob_name)
    blob.upload_from_filename(local_path)


def delete_blob(bucket_name: str, blob_name: str) -> None:
    client = get_storage_client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    blob.delete()