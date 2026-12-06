import json
import sys
from pathlib import Path

from .core import add_task, format_tasks

STORE = Path("tasks.json")


def load():
    return json.loads(STORE.read_text()) if STORE.exists() else []


def main(argv):
    if len(argv) >= 2 and argv[0] == "add":
        STORE.write_text(json.dumps(add_task(load(), " ".join(argv[1:]))))
    elif argv == ["list"]:
        print(format_tasks(load()))
    else:
        print("usage: python3 -m todo [add <title> | list]")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
