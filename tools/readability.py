"""Reading-level check for learner-facing course text.

Usage: python -I tools/readability.py FILE [FILE ...] [--limit 6] [--max-words 14] [--glossary PATH]

Reports, per file, the Flesch-Kincaid grade, average sentence length, and
lists sentences that are too long and hard words (3+ syllables) that are not
in the plain-words glossary. Words in that list are taught on first use, so they
count as 1 syllable for the grade.

Exit code 1 if any file is above the grade limit (after a 1-grade tolerance,
because formulas are rough) or has more than 10% over-long sentences.
Markdown headings, tables, code and links are stripped before scoring.
"""
import re
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Glossary path: --glossary PATH, else READABILITY_GLOSSARY env var, else project/plain-words.md.
# Glossary format: lines like "- **word** - meaning". Words listed are taught on first use.
import os
GLOSSARY = Path(os.environ.get("READABILITY_GLOSSARY", ROOT / "project" / "plain-words.md"))


def load_glossary():
    words = set()
    if GLOSSARY.exists():
        for line in GLOSSARY.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*[-*]\s*\*\*([^*]+)\*\*", line)
            if m:
                entry = m.group(1).lower()
                for w in re.findall(r"[a-zA-Z]+", entry):
                    words.add(w)
                # keep hyphenated entries whole (e.g. go-to-market), matching how words are tokenised
                for w in re.findall(r"[a-z][a-z'-]*", entry):
                    words.add(w.strip("'-"))
    return words


def syllables(word):
    w = word.lower()
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    count = len(re.findall(r"[aeiouy]{1,2}", w))
    return max(1, count)


def clean(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("|") or s.startswith("---"):
            continue
        s = re.sub(r"^[-*>]\s+|^\d+[.)]\s+", "", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        s = re.sub(r"[*_`]", "", s)
        if s and s[-1] not in ".!?:":
            s += "."
        lines.append(s)
    return " ".join(lines)


def analyse(path, glossary, limit, max_words):
    text = clean(Path(path).read_text(encoding="utf-8"))
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if re.search(r"[A-Za-z]", s)]
    words_all, syl_all, long_sents, hard = 0, 0, [], {}
    for s in sentences:
        words = re.findall(r"[A-Za-z][A-Za-z'-]*", s)
        if not words:
            continue
        words_all += len(words)
        for w in words:
            base = w.lower().strip("'-")
            if base in glossary:
                syl_all += 1
                continue
            n = syllables(base)
            syl_all += n
            if n >= 3:
                hard[base] = hard.get(base, 0) + 1
        if len(words) > max_words:
            long_sents.append(s)
    if not sentences or words_all == 0:
        return None
    asl = words_all / len(sentences)
    grade = 0.39 * asl + 11.8 * (syl_all / words_all) - 15.59
    return grade, asl, len(sentences), long_sents, hard


def main(argv):
    global GLOSSARY
    limit, max_words, files = 6.0, 14, []
    i = 0
    while i < len(argv):
        if argv[i] == "--limit":
            limit = float(argv[i + 1]); i += 2
        elif argv[i] == "--glossary":
            GLOSSARY = Path(argv[i + 1]); i += 2
        elif argv[i] == "--max-words":
            max_words = int(argv[i + 1]); i += 2
        else:
            files.append(argv[i]); i += 1
    if not files:
        print(__doc__)
        return 2
    glossary = load_glossary()
    failed = False
    for f in files:
        r = analyse(f, glossary, limit, max_words)
        if r is None:
            print(f"{f}: no text to score")
            continue
        grade, asl, n, long_sents, hard = r
        share_long = len(long_sents) / n
        bad = grade > limit + 1 or share_long > 0.10
        failed |= bad
        status = "FAIL" if bad else ("OK (above target, within tolerance)" if grade > limit else "OK")
        print(f"{f}: grade {grade:.1f} (target {limit:g}), {asl:.1f} words/sentence, {n} sentences -> {status}")
        for s in long_sents[:10]:
            print(f"  long sentence ({len(s.split())} words): {s[:140]}")
        if hard:
            top = sorted(hard.items(), key=lambda kv: -kv[1])[:15]
            print("  hard words (add to the glossary if taught, else replace): " + ", ".join(f"{w}({c})" for w, c in top))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
