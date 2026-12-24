import re
from pathlib import Path

SQL_FILE = Path(__file__).parent.parent / "sql" / "functions" / "CRUD"


def load_queries():
    with open(SQL_FILE, encoding="utf-8") as file:
        content = file.read()

    pattern = r"(?m)^-- ([a-z][a-z_]*)\s*\n(.*?;)"

    matches = re.findall(pattern, content, re.DOTALL)

    queries = {}

    for name, query in matches:
        if name in queries:
            raise ValueError(f"Duplicate query: {name}")

        queries[name] = query.strip()

    return queries


def get_query(name):
    queries = load_queries()

    if name not in queries:
        raise KeyError(
            f"Query '{name}' does not exist. Available: {', '.join(queries)}"
        )

    return queries[name]
