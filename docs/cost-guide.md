# Cost guide

Credits and plan limits are the real budget. This guide keeps cost low without lowering quality at the approval gates. The orchestrator follows it by default.

## What costs the most
1. Long-context agent runs (an agent that keeps a huge conversation open).
2. Full QA cycles over the whole course instead of the changed items.
3. Parallel agents (cost multiplies by the number running).
4. Re-reading big files again and again.
5. Browser automation with screenshots (images are expensive; prefer reading page text).

## Model choice
- Top model: the orchestrator's judgement, and final QA at approved gates.
- Mid model (for example Sonnet): drafting, fixes, re-checks, mechanical syncs of registers.
- Small model: search and file lookup.
In this repo the `builder`, `qa-recheck` and `learner-bot` wrappers in `.claude/agents/` set `model: sonnet`. To change: edit the `model:` line in that file (use `opus`, `haiku`, or delete the line to inherit the session model).

## Tactics
- Limited re-checks: only changed items, listed by id.
- Short hand-backs: put a word limit in every handoff (for example "under 150 words").
- One agent per piece. Avoid parallel runs unless the pieces are truly independent.
- Keep files small; split big ones. Read parts, not whole files.
- Use scripts for counting and extraction (`tools/readability.py`) instead of asking the model.
- Medium effort by default; raise it only for gate decisions.
- Free tools first (see `docs/video-toolkit.md`).
- Stop a bot loop at 3 cycles.

## Table
| Step | Typical cost | Recommended model | How to cut it |
|---|---|---|---|
| Grill intake | Low | Top (it is judgement and talking to the owner) | Batch easy defaults; read files instead of asking |
| Asset audit | High if many pages | Mid; small for search | Text extraction, not screenshots; one source at a time |
| Brief and blueprint | Medium | Mid draft, top for gate QA | One draft, one QA pass |
| Stage drafting | Medium | Mid | One lesson pack at a time; short templates |
| QA first review | Medium | Top at gates, mid otherwise | Review only the stage in scope |
| QA re-check | Low | Mid | Changed items only |
| Learner-bot loop | Medium to high | Mid | One persona first; run others only if needed |
| Platform build | High (screenshots) | Mid | Read text, screenshot only to confirm; template pages |
| Registers and syncs | Low | Mid or small | Use scripts |
| Audio briefing | Low | Mid | Short scripts; edge-tts is free |

## ChatGPT notes
- Plan limits (messages and file uploads) apply; check your plan.
- Use a Project so the knowledge files are uploaded once, not every chat.
- One role per chat; start a fresh chat for QA. Short chats cost less and drift less.
- Re-upload only the registers that changed.
