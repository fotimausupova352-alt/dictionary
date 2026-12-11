"""Embed the CEFR word lists into index.html.

Usage: python tools/cefr.py <cefrj-vocabulary-profile-1.5.csv> <octanove-vocabulary-profile-c1c2-1.0.csv>

Sources (openlanguageprofiles/olp-en-cefrj on GitHub):
  - CEFR-J Wordlist Version 1.5, compiled by Yukio Tono, Tokyo University of Foreign Studies (A1-B2)
  - Octanove Vocabulary Profile C1/C2 1.0, Octanove Labs, CC BY-SA 4.0 (C1-C2)

Each word keeps its lowest level across parts of speech. The result replaces the text
between the CEFR-DATA markers in index.html.
"""
import csv
import re
import sys
from pathlib import Path

LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]
best = {}

for path in sys.argv[1:3]:
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            level = row["CEFR"].strip().upper()
            if level not in LEVELS:
                continue
            for word in row["headword"].split("/"):
                word = word.strip().lower()
                # Only plain words and short phrases; the page matches lowercase text
                if not word or not re.fullmatch(r"[a-z][a-z' .-]*", word) or "|" in word:
                    continue
                if word not in best or LEVELS.index(level) < LEVELS.index(best[word]):
                    best[word] = level

groups = {lv: sorted(w for w, l in best.items() if l == lv) for lv in LEVELS}
data = "|".join(lv + ":" + ",".join(words) for lv, words in groups.items())

page = Path(__file__).resolve().parent.parent / "index.html"
text = page.read_text(encoding="utf-8")
start, end = "/*CEFR-DATA*/", "/*END-CEFR-DATA*/"
i, j = text.index(start) + len(start), text.index(end)
text = text[:i] + '"' + data + '"' + text[j:]
page.write_text(text, encoding="utf-8", newline="\n")
print(len(best), "words,", len(data) // 1024, "KB:", {lv: len(w) for lv, w in groups.items()})
