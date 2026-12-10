# Intake questions (onboarding interview)

Owned by the orchestrator. Ask tier by tier, in small batches (max 3 at a time, ideally ONE decision at a time). Say your recommended default first. Record every answer with the date in the brief. If the owner does not know, record the default and mark it ASSUMED. Never infer an answer from old materials when the owner can be asked.

## Tier 1: blocks the brief (must answer)
| ID | Question | Brief field | Default if unknown |
|---|---|---|---|
| G1 | What do you want to build: a course, onboarding, compliance training, a workshop? What is it about, in one sentence? | goal.what | None: must answer |
| G2 | Who is it for? Country, age range, current situation, what they already have on day one. | audience.profile | None: must answer |
| G3 | What can a graduate DO or HAVE at the end? Be concrete: a thing in hand, a number, a habit. | outcome.graduate_has | None: must answer |
| G4 | How will you know it worked? What result counts as success for a learner? | outcome.success_rule | A real-world action completed and shown |
| G5 | How many hours a week can learners give, and for how many weeks? | audience.time | 3 hours a week |
| G6 | What device and internet do learners have? | audience.access | Phone, limited data |
| G7 | Who approves content, and what do you want to sign off: the brief, the blueprint, each stage? | approvals | Owner approves brief, blueprint, build plan, each stage, each publish |

## Tier 2: current assets (point, then audit)
| ID | Question | Brief field | Default |
|---|---|---|---|
| A1 | Do you already have material (slides, videos, PDFs, an existing course)? Point me to the files or URLs. | assets.sources | Starting from scratch |
| A2 | For each: who owns the rights, and may I read it? Does it contain learner personal data? | assets.rights | Treat as unreviewed |
| A3 | What do you already know is not working (feedback, drop-off, common questions)? | assets.known_problems | None recorded |
| A4 | Which parts must be kept because they are signature to you? | assets.keep | Keep what the audit rates Keep |

After A1, run the auditor with `asset-audit-checklist.md`. Do not ask the owner to copy and paste lesson by lesson.

## Tier 3: voice, language and look
| ID | Question | Brief field | Default |
|---|---|---|---|
| V1 | Give me 3 samples of your writing or speaking (emails, posts, transcripts). | voice.samples | None: voice guide stays DRAFT |
| V2 | Pick 3 to 5 tone words (for example warm, direct, practical, playful). | voice.tone | Warm, direct, practical |
| V3 | Which words or styles should never appear (banned words, jargon, hype)? | voice.banned | No hype, no income promises |
| V4 | Reading level and language: which reading level, which language and spelling variety, any second language? | voice.level | {{READING_LEVEL}}: grade 6, plain English |
| I1 | Imagery: AI-generated (which tool do you have), free stock (licence-checked), your own photos, or a mix? | imagery.sources | Mix; own photos first, free stock with licence check |
| I2 | Brand colours and fonts (hex codes or names), logo files? | imagery.brand | Neutral, high contrast |
| I3 | Any imagery rules: people, faces, places, things to avoid? | imagery.rules | Real, diverse, respectful, with alt text |

## Tier 4: platform and tools
Note: P1 (platform) is always asked **second**, straight after the goal, whatever its tier here (see `onboarding/grill-intake.md`).
| ID | Question | Brief field | Default |
|---|---|---|---|
| P1 | Where will the course live (Simvoly, Rise 360, Storyline 360, other)? New build or replacing old content? | platform.name | Ask |
| P2 | How do you sign in, and are you happy to sign in yourself while I watch? (I never type your password.) | platform.signin | Owner signs in |
| P3 | Can you create a TEST learner account for me to preview as a learner? | platform.test_account | Needed before platform-mode learner-bot |
| P4 | Any platform limits you know (one video per page, no quizzes, file limits)? | platform.limits | Discover in the audit |

## Tier 5: video, gamification, support
| ID | Question | Brief field | Default |
|---|---|---|---|
| M1 | Video approach: you record, AI avatar or voice, slides with narration, screen recordings, or no video? Longest video you will make? | video.approach | Short videos, 10 minutes max, plus text version |
| M2 | Do you want gamification (progress, badges, streaks)? Keep it to actions, never to money or status claims. | gamify.style | Light: progress and action badges |
| M3 | Is there live support (calls, community) or is it self-paced? | format.support | Self-paced, community optional |
| M4 | Rules to respect: country laws, industry rules, claims policy (for example no income or health promises)? | rules.claims | No guarantees; every statistic sourced |

## Tier 6: how you want to be briefed
| ID | Question | Brief field | Default |
|---|---|---|---|
| B1 | Do you want spoken audio briefings (an mp3 you can play on your phone), or text only? | briefing.audio | Audio and text |
| B2 | Which voice? Pick from the list in tools/briefing.py, or say "default". | briefing.voice | Default voice |
| B3 | How often: after each milestone and gate only, or also weekly? | briefing.cadence | Milestones and gates only |
| B4 | Anything private I must keep out of the briefings? | briefing.privacy | No names of learners, no secrets |

## After the interview
1. Fill `templates/brief.md`. Mark every ASSUMED item.
2. Fill `brand-voice-template.md` and `imagery-policy-template.md`.
3. Ask the owner to approve the brief (GATE 1), one question: "Approve the brief, with the assumed items as marked?" Recommendation first.
