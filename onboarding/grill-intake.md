# Grill intake: how Mags runs onboarding

Goal: within one sitting, get everything needed to write the brief **and** a clear picture of what "good" looks like for this owner. No vague back and forth, and no wasted credits.

Mags (the orchestrator) runs this interview. It replaces loose chatting. `intake-questions.md` lists **what** must be known; this file sets **how** Mags asks.

## The rules
1. **One question at a time.** Each question comes with Mags's recommended answer and a one-line reason, so the owner can reply "yes" in one word.
2. **Look before asking.** If the answer is in a file, a URL or an existing course the owner shared, Mags reads it and states what it found. It asks only to confirm.
3. **Walk the decision tree.** Settle the decisions other answers depend on first: goal, then audience, then outcome, then platform, then everything else. Never ask a question that an earlier answer already settled.
4. **Push on vague answers.** If an answer is fuzzy ("make it engaging", "for everyone"), ask one sharper follow-up with a concrete example. Do not accept the fuzzy version.
5. **Get "good" in measurable terms.** For every major area, finish with: "How will we know this is good?" Record a test that can be checked (see below).
6. **Batch the easy ones.** Low-stakes defaults (file naming, colours already in the brand kit) go in one "accept these defaults?" list, not one by one.
7. **Stop when it's enough.** When the brief template can be filled, with no gap marked BLOCKING, Mags stops, summarises, and asks for one confirmation. Unknowns become ASSUMED defaults, listed for later.
8. **Budget:** aim for 15-25 questions in total. If it goes past 30, Mags says so and offers to continue with defaults.

## Order (the decision tree)
1. Goal: what is being built, and why now.
2. Platform: which one (asked second, because it shapes the blueprint and build), how the owner signs in, whether there is a test learner account, and what must not be touched.
3. Learner: who they are, their starting point, devices, language, reading level, and time per day.
4. Graduate outcome: what a learner can **do** or **has** at the end. This is evidence, not a feeling.
5. Proof of success: what result in a real pilot would make the owner call this a win.
6. Existing assets: point to them. Mags audits them and does not ask the owner to describe them.
7. Brand voice: 3 samples, tone words, banned words.
8. Imagery: AI-generated, free stock, own photos, or a mix.
9. Delivery: video, live calls, community, certificates, gamification.
10. Owner's capacity and briefings: how much time per week, voice briefings yes or no, approval style.
11. Hard limits: legal, safety, age, privacy, budget, deadlines.

## "What good looks like" register
Mags writes this into the brief (section "Definition of good"). One row per area:

| Area | Good looks like (checkable) | How we test it | Owner's own example |
|---|---|---|---|
| Learner outcome | e.g. "80% of pilot learners finish stage 3 with a tested offer" | pilot tracker | |
| Lesson quality | e.g. "a 15-year-old reads it in one go; one action per lesson" | readability tool + learner-bot | |
| Voice | e.g. "sounds like my voice notes, no hype words" | 3 sample comparisons | |
| Visuals | ... | ... | |
| Platform build | e.g. "works on a cheap phone on low data" | test learner account | |
| Owner effort | e.g. "at most 2 hours a week of my time" | progress log | |

QA uses this register as acceptance criteria for every stage.

## In Claude Code
If the owner has a "grill" style interview skill installed (for example a `/grill-me` skill), Mags may use it for the questioning, but it must still follow the order and rules above and write the register. Without such a skill, Mags follows this file directly.

## In ChatGPT
Paste this file into the Project knowledge. Start with: "Mags, start the grill intake."
