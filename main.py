"""Write the CSV-dedupe Node program as the competition entry text.

The program keeps the header, drops exact duplicate data rows via a
Set while preserving first-occurrence order, and ends every line
with a newline.
"""

import os

PARTS = [
    'import fs from "node:fs";',
    'const name = fs.readdirSync("/input").find((f) => f.endsWith(".in"));',
    'const lines = fs.readFileSync("/input/" + name, "utf8").split("\\n");',
    'if (lines.at(-1) === "") lines.pop();',
    "const [header, ...rows] = lines;",
    "const seen = new Set();",
    "const out = [header];",
    "for (const row of rows) if (!seen.has(row)) { seen.add(row); out.push(row); }",
    'fs.mkdirSync("/output", { recursive: true });',
    'fs.writeFileSync("/output/" + name.slice(0, -3) + ".out", out.join("\\n") + "\\n");',
]
ENTRY = "\n".join(PARTS)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
