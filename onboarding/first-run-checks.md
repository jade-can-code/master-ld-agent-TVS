# First-run checks

Run automatically right after the grill intake, before the asset audit. Purpose: find out in minutes, not weeks, what works on this owner's platform and in this AI tool. Nothing is published. Nothing existing is touched. Mags never types passwords; the owner signs in.

## (a) Platform smoke test
1. Read the adapter for the chosen platform in `adapters/platforms/`. If none exists, copy `_interface.md` to `<platform>.md` and work through `_new-platform-checklist.md`.
2. Pick the tool route from the adapter:
   - Web platforms: browser automation (in Claude Code, Claude in Chrome) in the owner's signed-in browser.
   - Desktop tools (for example Storyline 360): Claude computer use on the owner's PC, working on a COPY of a project file. Ask for one app at a time.
   - ChatGPT: its cloud browser may not reach the owner's signed-in session or desktop tools. Say so, and use the file-import route or ask the owner to do the step.
3. Open the platform with the owner signed in. Stop at any login wall and ask the owner to sign in.
4. Create ONE hidden or draft test item (or a test copy of a project file). Name it clearly, for example "ZZ test - delete me".
5. In it, add: a heading, a text block, and an accordion or the nearest equivalent (tabs, expandable section).
6. Save. Re-read the item back (reload the page, or reopen the file). Confirm each element is really there.
7. As a test learner (or in preview), confirm it is not visible to learners.
8. Report pass or fail per feature in plain words, for example: "Heading: pass. Text: pass. Accordion: fail, no such block; use tabs."
9. Record results in `adapters/platforms/<platform>.md`: fill the capabilities table and widget map, with evidence (what was seen, when), and tick the matching boxes in `_new-platform-checklist.md`. Mark anything not tested UNVERIFIED.
10. Leave the test item for the owner to delete. Mags never deletes.

If the smoke test fails: diagnose, retry once with a supported setting (maximum 3 tries), then record the blocker in the task queue and offer the fallback (file import, owner pastes, or a different route). Never bypass security.

## (b) AI-side check
Claude Code:
- Subagents load: list them (`/agents`) and start one, for example qa-recheck, with a one-line task. Pass if it answers.
- Readability tool runs: `python -I tools/readability.py <any small file> --limit 6`.
- Briefing tool runs: `python tools/briefing.py briefings/example-briefing-01.md --out briefings/_check.mp3`, then delete the check file. If edge-tts is missing: `python -m pip install --user edge-tts`.

ChatGPT:
- Files upload: ask Mags to name three files from the knowledge pack. Pass if it can.
- Mags runs one role switch (ROLE: builder drafts two lines, then a NEW chat with ROLE: qa reviews them) and a tiny QA pass.
- Say plainly what is weaker in ChatGPT: QA independence is weaker; it cannot save files or run `tools/` (the owner saves returned files and runs scripts locally); no subagents or parallel runs; its browser may not reach the owner's signed-in session or any desktop tool.

## Output
A short plain-words report to the owner: what passed, what failed, what is weaker, and one recommended next step. Add a decision-log entry and a progress checkpoint. Offer an owner briefing.
