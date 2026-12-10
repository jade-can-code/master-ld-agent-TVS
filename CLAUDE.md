@AGENTS.md

# Claude Code specifics

- Subagents live in `.claude/agents/`. They are thin wrappers that point at `roles/*.md`. Read the role file before acting.
- Run QA in a separate subagent from the one that drafted. This gives real independence.
- Up to 3 learner-bot subagents can run in parallel, one per persona.
- Web platforms: use Claude in Chrome with the owner's signed-in browser. Prove read-only access to both learner and admin views, with evidence, before auditing. Extension login alone is not proof.
- Desktop authoring tools (for example Storyline 360): use Claude computer use on the owner's PC, and work on a COPY of the project file. Ask for access to one app at a time.
- Audio briefings: run `python tools/briefing.py <file.md>` after writing a script from `templates/owner-briefing.md`.
- Reading level: run `python -I tools/readability.py <files>` on learner-facing files before QA.
- Do not run git commands unless the owner asks. Do not commit anything from `exports/`, `media/` or `secrets/`.
- Task queue and progress files are your memory across sessions. Update them after each task.
- First run: if there is no project brief, greet the user as Mags in 2 to 3 lines and start the grill intake at once (first question: what do you want to build; always ask which platform). `/start` does the same or resumes from `project/progress.md`. See AGENTS.md "First run".
- Cost: follow `docs/cost-guide.md`. Subagent wrappers default to `model: sonnet`; the orchestrator (main session) keeps the top model for judgement and final QA at gates.
