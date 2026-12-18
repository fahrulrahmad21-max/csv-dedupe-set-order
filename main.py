LINE = 'import fs from "node:fs";\nconst name = fs.readdirSync("/input").find((f) => f.endsWith(".in"));\nconst lines = fs.readFileSync("/input/" + name, "utf8").split("\\n");\nif (lines.at(-1) === "") lines.pop();\nconst [header, ...rows] = lines;\nconst seen = new Set();\nconst out = [header];\nfor (const row of rows) if (!seen.has(row)) { seen.add(row); out.push(row); }\nfs.mkdirSync("/output", { recursive: true });\nfs.writeFileSync("/output/" + name.slice(0, -3) + ".out", out.join("\\n") + "\\n");'
import os
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(LINE)
