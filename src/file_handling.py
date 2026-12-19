"""Module 15: File Handling. Educational reusable implementations."""

import csv
import json
from pathlib import Path


def write_text(path, text):
    return Path(path).write_text(text, encoding="utf-8")


def read_text(path):
    return Path(path).read_text(encoding="utf-8")


def write_json(path, data):
    with Path(path).open("w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)


def read_json(path):
    with Path(path).open(encoding="utf-8") as handle:
        return json.load(handle)


def read_csv(path):
    with Path(path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))
