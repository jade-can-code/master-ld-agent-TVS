# project/

This folder is intentionally empty. The user's own course lives here, or better, in a separate private repo.

Recommended: create a new private repo per course (for example `my-course-project`). Copy this skeleton's `templates/` into it as you go, and keep these folders:

```
brief.md  blueprint.md  platform-build-plan.md
stage-1/ stage-2/ ...      (lesson packs)
registers: decision-log.md progress.md task-queue.md build-log.md source-register.md qa-report.md
learner-bot/               (personas, feedback register)
briefings/                 (spoken scripts and mp3s)
exports/ media/ secrets/   (git-ignored, never committed)
```

Why separate: the skeleton stays free of course content, credentials and learner data, so you can reuse it for the next course and share it safely.
If you keep the course in this folder anyway, `.gitignore` still blocks exports, media and secrets. Verify the repo is private before pushing.
