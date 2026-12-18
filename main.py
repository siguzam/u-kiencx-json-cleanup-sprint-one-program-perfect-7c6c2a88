import os

# JSON Cleanup Sprint: entry.txt is the Node.js 22 program itself,
# gate cap 1000 characters. It reads a JSON array from stdin, keeps
# the first record per id, sorts by ascending numeric id, and writes
# the array to stdout with every field preserved.
program = """// First record per id wins; survivors sort by numeric id.
const fs = require("fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);
process.stdout.write(JSON.stringify(sorted));
"""


def check(text):
    assert 1 <= len(text) <= 1000, len(text)
    assert "readFileSync(0" in text and "Map" in text
    return text


program = check(program)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(program)
print(len(program), "chars")
