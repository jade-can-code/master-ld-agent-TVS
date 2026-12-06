# Asset audit checklist

Run by the auditor, read-only. Complete for each source. Record in inventory and gap register.

## 1. Access proof (before auditing)
- [ ] Opened a representative learner view page. Evidence noted (title, date, what was visible).
- [ ] Opened a representative admin or editor view page (if a platform). Evidence noted.
- [ ] Extension or tool login alone is NOT proof. A page must have been opened and read.
- [ ] Areas intentionally not opened (members, moderation, billing, API keys): listed.

## 2. Inventory (one row per module, lesson, asset)
- [ ] Title, order, format (video, slides, text, quiz, file, link), duration, owner of rights.
- [ ] Access status: REVIEWED / PARTIAL / NOT REVIEWED / BLOCKED, with reason.
- [ ] Transcript or captions available: yes, no, unknown.
- [ ] Source id from the source register on every row.

## 3. Score against the owner's outcomes
For each desired outcome from the brief:
- [ ] Which lessons support it? Which assessment checks it?
- [ ] Evidence of a real-world action, not only knowledge.
- [ ] Gaps, with priority P1 to P3 and confidence high, medium, low.
- [ ] Decision: Keep, Improve, Rebuild, Remove, or NOT REVIEWED.

## 4. Quality scan
- [ ] Prerequisites stated and met. Cognitive load: new ideas per lesson, new tools per lesson.
- [ ] Reading level of text against {{READING_LEVEL}}.
- [ ] Accessibility: captions, text versions, alt text, contrast, downloadable worksheets.
- [ ] Accuracy: dated, sourced, or flagged VERIFY.
- [ ] Rights: own content, licensed, or unknown. Famous names, copied book material, unlicensed images.
- [ ] Privacy: any learner personal data seen. Do not copy it. Note its location only.

## 5. Platform scan (if a platform)
- [ ] Capabilities seen (read-only): course structure, lesson types, video, quizzes, files, community, gamification, access rules, drafts or hidden pages.
- [ ] Mark each: YES (seen), NOT SEEN, or UNVERIFIED. Absence is NOT SEEN, not NO.

## 6. Output
- [ ] inventory.csv, gap-register.csv, audit-summary.md, source-register.md.
- [ ] Hand to QA for audit review. Fix and retest, max 3 cycles.
