# Using this skeleton with OpenAI Codex

- Codex reads AGENTS.md from the repo root automatically. That file is the single source of truth, so nothing else needs to be copied.
- Codex can read and write the repo and run the tools: `python -I tools/readability.py ...` and `python tools/briefing.py ...`.
- Roles run in turn, not in parallel as separate subagents. Start each task with: "Act as the <role>. Read roles/<role>.md first." Do the work, then stop.
- QA independence: start a NEW Codex session or thread for QA, give it only the files under review, the rubric and the brief. Do not let the same thread draft and review.
- Order of work follows the gates in AGENTS.md. Stop at each gate and ask the owner.
- Task state lives in task-queue.md and progress.md. At the start of each session, read them and resume.
- Sandboxing: keep Codex in a mode that asks before network access or deleting files. Do not give it credentials. Never let it run git push without the owner's yes.
- Browser or desktop building: Codex does not drive the owner's signed-in browser or desktop apps. Use the platform's import route (see adapters/platforms/) or hand the build step to Claude with computer use or Claude in Chrome.
- If something here does not match your Codex version, AGENTS.md still applies. Record the difference in decision-log.md.
