# Master L&D Agent (skeleton)

> **Status: beta (December 2026).** Tested: the tools run from a fresh copy, Mags starts the interview on "hi", install commands are verified, and the Excel blueprint builds. Not yet proven: the automatic start-up hook in a live session, the ChatGPT setup, and building on platforms other than Simvoly (the Rise and Storyline guides are outlines with steps marked VERIFY; Mags' first-run checks test them on your platform). No pilot results yet. Please report problems on the Issues tab.

A reusable, content-free template for an AI agent system that builds learning courses. It interviews the owner, audits existing assets, writes a brief and blueprint, drafts one stage at a time, tests with simulated learners, builds hidden pages on the owner's platform, and publishes only when the owner says so. It works in Claude Code and in ChatGPT (Projects and Codex). It contains no course content, credentials or learner data. Fill `{{COURSE_NAME}}`, `{{AUDIENCE}}`, `{{COUNTRY}}`, `{{PLATFORM}}`, `{{READING_LEVEL}}` through the onboarding interview.

## Start here
Open the folder in Claude Code (or your ChatGPT Project) and say hi. Mags takes it from there. No magic phrase is needed. (`/start` also works in Claude Code.)

## How it works in 5 steps
1. Mags interviews you, one question at a time, and asks which platform you build on.
2. Mags runs first-run checks: one hidden test item on your platform, plus a check of the AI tools. Nothing is published.
3. Mags writes a brief and a blueprint. You approve each.
4. One stage at a time: draft, independent QA, simulated learners, your approval.
5. Mags builds it hidden on your platform. It goes live only when you say publish.

## What is in the box
```
AGENTS.md  CLAUDE.md  README.md
.claude/       agents/ (wrappers), commands/start.md, settings.json (SessionStart reminder)
roles/         7 role files
onboarding/    grill-intake, intake-questions, first-run-checks, templates
adapters/platforms/   interface, new-platform checklist, example adapters
templates/     brief, blueprint, lesson pack, registers
rubrics/       lesson, readability, safety
tools/         briefing.py, readability.py
docs/          build-outline, video-toolkit, cost-guide, quick-start-walkthrough
examples/mini-course/  fictional worked example + preview.html
chatgpt/       project instructions, knowledge pack, Codex notes
briefings/     example and quick-start audio
project/       where the real course lives
```

In short: `AGENTS.md` (rules, the single source of truth) | `CLAUDE.md` | `roles/` (7 roles) | `.claude/agents/` | `chatgpt/` | `onboarding/` | `templates/` | `rubrics/` | `adapters/platforms/` | `tools/` | `docs/build-outline.md` (the 12-phase plan) | `project/` | `briefings/` (example script and mp3)

## 10-minute setup

### A. Claude Code
1. Copy this folder to a new location (for example `my-course-agent`). Keep the course itself in a separate private repo (see `project/README.md`).
2. Optional (for audio briefings): install Python 3 and run `python -m pip install --user edge-tts`. Skip it and Mags gives briefings as text; Mags can also walk you through it later.
3. Open the folder in Claude Code. It reads `CLAUDE.md`, which imports `AGENTS.md`.
4. Only when Mags is ready to build on a web platform: install Claude in Chrome and sign in to your platform yourself. Mags tells you when.
5. Say hi (or type `/start`). Mags interviews you one question at a time, each with a recommended answer, reads your files instead of asking, and ends with a "Definition of good" checklist that QA uses (`onboarding/grill-intake.md`).
6. Optional: copy `tools/briefing.config.example.json` to `tools/briefing.config.json` and pick a voice.

### B. ChatGPT
Projects:
1. Create a new Project. Paste `chatgpt/project-instructions.md` into its Instructions.
2. Upload the files listed in `chatgpt/knowledge-pack/README.md`.
3. Start a chat and say hi. Save the files it returns into your own project folder and re-upload updated registers after each session.
4. For QA, open a NEW chat in the Project and say "ROLE: qa".

Codex:
1. Open the repo in Codex. It reads `AGENTS.md` automatically.
2. Start each task with "Act as the <role>. Read roles/<role>.md first." See `chatgpt/codex-notes.md`.

## How the pipeline works
Twelve phases, detailed in `docs/build-outline.md`: onboarding, asset audit, brief, blueprint, platform build plan and preview, piece-by-piece stage drafting, learner-bot loop, video production, hidden build, owner check, publish and replace old content, real pilot. Approval gates: brief, blueprint, build plan, each stage, each publish. Only one stage at a time moves through draft, QA, approval, hidden build and publish. QA gets at most 3 fix cycles per failed check, then asks the owner. After each milestone the briefer writes a short spoken script (`templates/owner-briefing.md`) and can make an mp3.

## Audio briefings
```
python -m pip install --user edge-tts
python tools/briefing.py briefings/example-briefing-01.md
```
Voice: `--voice`, or env var `BRIEFING_VOICE`, or `tools/briefing.config.json`. Voices are listed at the top of `tools/briefing.py`. Privacy: the text is sent to Microsoft's speech service. Never include private data. If edge-tts cannot run (no internet, pip blocked), the script exits with a message. Deliver the text script instead, and read it with ChatGPT voice mode or any text-to-speech reader. `briefings/example-briefing-01.mp3` is a sample made from the fictional example.

## Reading level
`python -I tools/readability.py <files> --limit 6 --glossary project/plain-words.md`. The glossary path can also be set with `READABILITY_GLOSSARY`.

## More guides
`docs/video-toolkit.md` (free video tools, HyperFrames recipe), `docs/cost-guide.md` (credits and model choice), `docs/quick-start-walkthrough.md` (2-minute narration, audio in `briefings/`), `examples/mini-course/` (worked example; open `preview.html`), `onboarding/first-run-checks.md`.

## Honest limits
- QA independence: in Claude Code, QA is a separate subagent. In a single ChatGPT chat, the same model drafts and reviews, so independence is weak. Use a new chat per role, ideally a different session for QA, and have a human skim QA results.
- ChatGPT Projects cannot write to your disk or run local scripts. You save the returned files yourself and run `tools/` on your computer.
- Desktop apps (for example Storyline 360) need Claude computer use on your PC, or a file-import route. ChatGPT's cloud browser cannot drive them.
- Platform automation is fragile (drag and drop, changing menus). The adapters use template pages and a hidden test page to reduce risk. The Rise 360 and Storyline 360 adapters are outlines marked VERIFY.
- Simulated learners find confusion. They never prove the course works.
- The ChatGPT adapter needs a real test run by the owner before it is called supported.
- The agent cannot run in the background after the session stops.
- This is not legal, tax or financial advice. Content in regulated areas needs a human expert reviewer.

## Safety summary
Read-only until the plan is approved. Then hidden or draft only. Never delete. Publish only on your word. No credentials in the repo. You sign in yourself.

## Licence and credit
MIT licence (see `LICENSE`): free to use, change and share, including for paid work, as long as you keep the copyright notice and credit **jade-can-code**.

## Feedback and problems
Open an issue on this repo's **Issues** tab: say what you tried, which AI (Claude or ChatGPT) and which platform, and what happened. Never paste passwords, API keys or learner data into an issue.
