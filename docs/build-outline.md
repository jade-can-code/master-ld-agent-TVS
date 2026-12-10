# Build outline: end to end

This is the full path from first conversation to a real pilot. Phases 6 to 11 repeat per stage. Each phase lists who does it, inputs, outputs, gates, the owner's time, and what the voice briefing says. Owner times are estimates; replace them with real numbers in the brief. The briefing structure is always the 7 parts in `templates/owner-briefing.md`: greeting, what was built, where we are, what is needed from you (with minutes), learner-bot highlights, risks, coming next.

## Overview
| Phase | Who | Gate | Owner time |
|---|---|---|---|
| 1. Onboarding | Orchestrator asks; owner answers. | None. Owner may stop at any time. | 30 to 45 minutes, in small sittings. |
| 1b. First-run checks | Orchestrator, with the owner signed in. | Failures reported per feature; nothing published or touched. | 5 to 10 minutes (sign in once). |
| 2. Asset audit | Auditor (read-only), then QA. | QA PASS (max 3 cycles). Owner signs in; agent never types credentials. | 10 minutes to sign in and grant access; later 5 minutes to read the summary. |
| 3. Brief | Orchestrator and builder; owner approves. | GATE 1: owner approves the brief. | 15 minutes to read and answer. |
| 4. Blueprint | Builder, then QA; owner approves. | QA draft review PASS, then GATE 2: owner approves the blueprint. | 20 to 30 minutes to review. |
| 5. Platform build plan and preview | Platform-builder plans (no platform writes yet), QA; owner approves. | GATE 3: owner approves the plan and the single hidden build-lab test page. | 15 to 20 minutes. |
| 6. Piece-by-piece stage drafting | Builder, then QA. Repeat per stage. | QA PASS on the stage, readability check passed, then GATE 4: owner approves this stage. | 20 to 30 minutes per stage to review. |
| 7. Learner-bot loop | Learner-bot, orchestrator, builder, QA. | No open BLOCKER or MAJOR, max 3 re-runs per day. Results are SIMULATED, not validation. | About 5 minutes to read the highlights. |
| 8. Video production | Owner records (or uses the chosen AI tool); builder supplies briefs and scripts. | Owner checks each video against its text version and the quality checklist. | Varies by volume. Estimate per lesson in the brief; batch per stage. |
| 9. Hidden build | Platform-builder, then QA build review. | QA build review PASS. Nothing visible to learners. | None while it builds. Owner signs in if asked. |
| 10. Owner check | Owner; orchestrator supports. | Owner says 'publish stage N' or asks for changes. | 20 to 40 minutes per stage. |
| 11. Publish and replace old content | Platform-builder, only on the owner's word. | GATE 5, per stage. Deleting anything needs a separate explicit yes. | 5 minutes to confirm and spot check. |
| 12. Real pilot | Owner runs it with real learners; agents help analyse. | Owner reviews results before any expansion. | Owner-defined: recruiting and follow-up, typically a few hours a week. |

## Phase 1. Onboarding
- **Who does it:** Orchestrator asks; owner answers.
- **Inputs:** Owner's goals and preferences; `onboarding/intake-questions.md`.
- **Outputs:** Tier 1 to 6 answers recorded; draft brand voice guide and imagery policy; ASSUMED list.
- **Gates:** None. Owner may stop at any time.
- **Owner's time:** 30 to 45 minutes, in small sittings.
- **Voice briefing says:** Welcome. What the interview covered, which answers are assumed, and the one next job: point me to your existing materials, or say you have none.

## Phase 1b. First-run checks
- **Who does it:** Orchestrator (Mags), right after the intake.
- **Inputs:** The chosen platform and its adapter; the owner signed in.
- **Outputs:** A platform smoke-test result (one hidden test item, pass or fail per feature) recorded in a new adapter file; an AI-side check result.
- **Gates:** None. Nothing is published and nothing existing is touched. See `onboarding/first-run-checks.md`.
- **Owner's time:** 5 to 10 minutes to sign in.
- **Voice briefing says:** What worked, what did not, and any limits to plan around.

## Phase 2. Asset audit
- **Who does it:** Auditor (read-only), then QA.
- **Inputs:** Files, exports, URLs, or signed-in learner and admin views; `asset-audit-checklist.md`.
- **Outputs:** Inventory, gap register, audit summary, source register, access proof, QA audit review.
- **Gates:** QA PASS (max 3 cycles). Owner signs in; agent never types credentials.
- **Owner's time:** 10 minutes to sign in and grant access; later 5 minutes to read the summary.
- **Voice briefing says:** What was reviewed and what was not. Top three gaps. Anything blocked.

## Phase 3. Brief
- **Who does it:** Orchestrator and builder; owner approves.
- **Inputs:** Interview answers and audit.
- **Outputs:** `brief.md` with every assumption flagged.
- **Gates:** GATE 1: owner approves the brief.
- **Owner's time:** 15 minutes to read and answer.
- **Voice briefing says:** One decision: approve the brief. Recommendation first. Which assumptions matter most.

## Phase 4. Blueprint
- **Who does it:** Builder, then QA; owner approves.
- **Inputs:** Approved brief, audit, rubrics.
- **Outputs:** `blueprint.md`: outcome map, stages, lessons, progression, assessments, case-study slots.
- **Gates:** QA draft review PASS, then GATE 2: owner approves the blueprint.
- **Owner's time:** 20 to 30 minutes to review.
- **Voice briefing says:** The plan in numbers: stages, lessons, minutes per lesson. One decision: approve the blueprint.

## Phase 5. Platform build plan and preview
- **Who does it:** Platform-builder plans (no platform writes yet), QA; owner approves.
- **Inputs:** Approved blueprint; platform adapter; read-only platform access.
- **Outputs:** `platform-build-plan.md`; structure map; widget map; one rendered preview of a lesson page; build-lab test list.
- **Gates:** GATE 3: owner approves the plan and the single hidden build-lab test page.
- **Owner's time:** 15 to 20 minutes.
- **Voice briefing says:** What goes where. How it will look. The two things I need: a test learner account and a yes to the hidden test page.

## Phase 6. Piece-by-piece stage drafting
- **Who does it:** Builder, then QA. Repeat per stage.
- **Inputs:** Approved blueprint and one stage at a time.
- **Outputs:** Lesson pack per lesson (plan, video brief, script outline, text, worksheet, checkpoint) and a case study per module.
- **Gates:** QA PASS on the stage, readability check passed, then GATE 4: owner approves this stage.
- **Owner's time:** 20 to 30 minutes per stage to review.
- **Voice briefing says:** What the stage covers, readability result, two or three things to check. One decision: approve stage N.

## Phase 7. Learner-bot loop
- **Who does it:** Learner-bot, orchestrator, builder, QA.
- **Inputs:** The approved or QA-passed stage; personas.
- **Outputs:** Day logs, feedback register rows, fixes, re-runs.
- **Gates:** No open BLOCKER or MAJOR, max 3 re-runs per day. Results are SIMULATED, not validation.
- **Owner's time:** About 5 minutes to read the highlights.
- **Voice briefing says:** Where simulated learners got stuck and what was fixed. A reminder that only real learners prove it works.

## Phase 8. Video production
- **Who does it:** Owner records (or uses the chosen AI tool); builder supplies briefs and scripts.
- **Inputs:** Approved video briefs; video production guide choices from the brief.
- **Outputs:** Videos with captions, in `media/` (not Git), file names matched to lessons.
- **Gates:** Owner checks each video against its text version and the quality checklist.
- **Owner's time:** Varies by volume. Estimate per lesson in the brief; batch per stage.
- **Voice briefing says:** Which videos are needed this week, how long each takes, what the owner should record first.

## Phase 9. Hidden build
- **Who does it:** Platform-builder, then QA build review.
- **Inputs:** Owner-approved stage files; approved build plan; owner's signed-in browser or import route.
- **Outputs:** Hidden or draft pages, build log, list of links to check.
- **Gates:** QA build review PASS. Nothing visible to learners.
- **Owner's time:** None while it builds. Owner signs in if asked.
- **Voice briefing says:** What was built hidden, where to look, that nothing is visible to learners.

## Phase 10. Owner check
- **Who does it:** Owner; orchestrator supports.
- **Inputs:** Hidden pages as a test learner; build log.
- **Outputs:** Owner's list of changes, or the words 'publish stage N'.
- **Gates:** Owner says 'publish stage N' or asks for changes.
- **Owner's time:** 20 to 40 minutes per stage.
- **Voice briefing says:** Links to check, what to look for, one question: publish this stage?

## Phase 11. Publish and replace old content
- **Who does it:** Platform-builder, only on the owner's word.
- **Inputs:** The owner's 'publish stage N'; swap map; rollback note.
- **Outputs:** New pages visible; old content hidden (never deleted); build log and rollback record.
- **Gates:** GATE 5, per stage. Deleting anything needs a separate explicit yes.
- **Owner's time:** 5 minutes to confirm and spot check.
- **Voice briefing says:** What is now live, what was hidden, how to roll back.

## Phase 12. Real pilot
- **Who does it:** Owner runs it with real learners; agents help analyse.
- **Inputs:** Published stages; a small group of real learners; consent and privacy rules.
- **Outputs:** Real feedback, completion and outcome data; decision-log updates; fixes through the pipeline.
- **Gates:** Owner reviews results before any expansion.
- **Owner's time:** Owner-defined: recruiting and follow-up, typically a few hours a week.
- **Voice briefing says:** Real learner results versus the graduate outcome, honestly. What to fix before the next group.

## Supporting guides
- Worked example of every output type: `examples/mini-course/` (open `preview.html`).
- Video options and recipes: `docs/video-toolkit.md`. Credits and model choice: `docs/cost-guide.md`. Two-minute tour: `docs/quick-start-walkthrough.md`.

## Rules that apply to every phase
- One stage at a time: drafted, QA'd, owner-approved, built hidden, published on the owner's word.
- QA is independent. Max 3 cycles per failed check, then a blocker goes to the owner.
- Read-only until Gates 2 and 3. After that, hidden or draft only. Never delete.
- Simulated learners are not validation.
- After each phase, update progress and the task queue, then brief the owner.
- Resuming: read progress and the task queue at session start, continue at the first unfinished task.

> Blueprint phase: use the house Excel format in `docs/blueprint-format.md` (`tools/make_blueprint_template.py`).
