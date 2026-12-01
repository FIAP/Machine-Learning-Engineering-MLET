import argparse
import random
import time
from urllib import request


def post_predict(base_url: str, value: float) -> None:
    payload = ('{"value": %.3f}' % value).encode("utf-8")
    req = request.Request(
        url=f"{base_url}/predict",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with request.urlopen(req, timeout=3):
        pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple load generator for lab 8.3")
    parser.add_argument("--url", default="http://localhost:8000", help="Base API URL")
    parser.add_argument("--requests", type=int, default=300, help="Total requests")
    parser.add_argument("--sleep-ms", type=int, default=20, help="Sleep between requests")
    args = parser.parse_args()

    for idx in range(args.requests):
        value = random.uniform(-15, 15)
        post_predict(args.url, value)
        if (idx + 1) % 50 == 0:
            print(f"sent={idx + 1}")
        time.sleep(args.sleep_ms / 1000.0)

    print("load generation finished")


if __name__ == "__main__":
    main()
