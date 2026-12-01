from __future__ import annotations

import subprocess
import sys


def main() -> None:
    subprocess.check_call([sys.executable, "generate_data.py"])
    subprocess.check_call([sys.executable, "train_kmeans.py"])


if __name__ == "__main__":
    main()