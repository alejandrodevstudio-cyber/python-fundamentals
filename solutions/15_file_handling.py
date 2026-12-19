"""Module 15: File Handling — Solutions."""


# Exercise 1: Write UTF-8 text to a temporary file.
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as folder:
    path = Path(folder) / "note.txt"
    path.write_text("Hello", encoding="utf-8")
    print(path.read_text(encoding="utf-8"))


# Exercise 2: Count lines in a text string.
print(len("one\ntwo".splitlines()))


# Exercise 3: Serialize a dictionary as JSON.
import json
print(json.dumps({"active": True}))


# Exercise 4: Decode a JSON array.
import json
print(json.loads("[1, 2, 3]"))


# Exercise 5: Read CSV rows from a string.
import csv
from io import StringIO
print(list(csv.DictReader(StringIO("name,age\nAda,30\n"))))
