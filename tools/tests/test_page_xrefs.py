#!/usr/bin/env python3
"""Self-test for page-xrefs.lua's section numbering.

Builds a tiny project of two pages and runs the filter through Quarto's Pandoc,
with a stub for the `quarto` Lua module, on a page that links to the other.
The other page has no "#" heading and two "##" sections that each hold "###"
headings, which is the shape that left a deeper counter uncleared (mds#939):
the "###" in the second "##" must number 0.2.1, not 0.2.3.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FILTER = Path(__file__).resolve().parent.parent.parent / "page-xrefs.lua"

TARGET = """---
title: "Target"
---

## First {#sec-a}

### One {#sec-a1}

### Two {#sec-a2}

## Second {#sec-b}

### Three {#sec-b1}

# Top {#sec-c}

## Under {#sec-c1}
"""

SOURCE = """---
title: "Source"
page-xrefs:
  - index: source.qmd
    pages: [source.qmd, target.qmd]
---

[a](#sec-a) [a1](#sec-a1) [a2](#sec-a2) [b](#sec-b) [b1](#sec-b1) [c](#sec-c) [c1](#sec-c1) @sec-b1
"""

# The filter reads only these parts of Quarto's Lua module.
STUB = """
quarto = {
  project = { directory = PROJECT },
  doc = {
    input_file = PROJECT .. "/source.qmd",
    is_format = function(f) return f == "html" end,
  },
}
return dofile(FILTER)
"""

EXPECTED = {
    "sec-a": "Section 0.1",
    "sec-a1": "Section 0.1.1",
    "sec-a2": "Section 0.1.2",
    "sec-b": "Section 0.2",
    "sec-b1": "Section 0.2.1",
    "sec-c": "Section 1",
    "sec-c1": "Section 1.1",
}


def pandoc_command():
    if shutil.which("quarto"):
        return ["quarto", "pandoc"]
    if shutil.which("pandoc"):
        return ["pandoc"]
    sys.exit("neither quarto nor pandoc is on PATH; install one to run this test")


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "target.qmd").write_text(TARGET)
        (root / "source.qmd").write_text(SOURCE)
        stub = root / "stub.lua"
        # Separate filters do not share globals, so the stub loads the filter.
        stub.write_text(
            f"PROJECT = {json.dumps(str(root))}\n"
            f"FILTER = {json.dumps(str(FILTER))}\n{STUB}"
        )
        result = subprocess.run(
            pandoc_command()
            + [
                str(root / "source.qmd"),
                "--from", "markdown",
                "--to", "json",
                "--lua-filter", str(stub),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            sys.exit(f"pandoc failed:\n{result.stderr}")
        doc = json.loads(result.stdout)
        labels = doc["meta"]["page-xrefs-math"]["c"]
        failures = []
        for sec_id, want in EXPECTED.items():
            entry = labels.get(sec_id)
            got = None
            if entry:
                label = entry["c"]["label"]
                if label["t"] == "MetaString":
                    got = label["c"]
                else:
                    got = "".join(
                        part["c"] if part["t"] == "Str" else " "
                        for part in label["c"]
                    )
                got = got.replace(" ", " ")
            if got is None or not got.startswith(want + " in "):
                failures.append(f"{sec_id}: want {want!r}, got {got!r}")
        if failures:
            print("FAIL\n" + "\n".join(failures))
            return 1
        print(f"ok: {len(EXPECTED)} section numbers checked")
        return 0


if __name__ == "__main__":
    sys.exit(main())
