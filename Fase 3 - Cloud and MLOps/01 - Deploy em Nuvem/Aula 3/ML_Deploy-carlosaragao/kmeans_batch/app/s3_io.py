import boto3
from typing import Optional

s3 = boto3.client("s3")


def get_oldest_object(bucket: str, prefix: str) -> Optional[dict]:
    paginator = s3.get_paginator("list_objects_v2")
    objects = []

    for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            if key.endswith("/"):
                continue
            objects.append(obj)

    if not objects:
        return None

    objects.sort(key=lambda x: x["LastModified"])
    return objects[0]


def download_file(bucket: str, key: str, local_path: str) -> None:
    s3.download_file(bucket, key, local_path)


def upload_file(local_path: str, bucket: str, key: str) -> None:
    s3.upload_file(local_path, bucket, key)


def delete_file(bucket: str, key: str) -> None:
    s3.delete_object(Bucket=bucket, Key=key)