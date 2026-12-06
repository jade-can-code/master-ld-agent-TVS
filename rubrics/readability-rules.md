# Readability rules
- Target reading level: {{READING_LEVEL}} (a grade number, for example 6). The checker allows a 1 grade tolerance.
- Sentences: aim under 14 words (change with `--max-words`). No more than 10 percent over the limit.
- Everyday words. If a hard word (3 or more syllables) is needed, teach it on first use and add it to the plain-words glossary.
- One idea per sentence. Active voice. "You" for the learner.
- Numbers as digits in text lessons; as words in spoken scripts.
- Headings and lists help, but each list item should be a full short sentence.
- Run: `python -I tools/readability.py <files> --limit 6`. Set the glossary with `--glossary path` or the `READABILITY_GLOSSARY` env var.
- Formula is rough. A person reads the flagged sentences. Fix FAILs before QA.
- Non-English courses: the formula is English only. Use a native reviewer and record UNVERIFIED for the score.
