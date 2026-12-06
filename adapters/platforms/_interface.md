# Platform adapter interface

Curriculum logic and QA are platform-agnostic. Each platform has one adapter file in this folder, `<platform>.md`, with these sections. The auditor fills the read-only parts first. Mark each fact YES (seen), NOT SEEN, UNVERIFIED, or VERIFY.

## 1. Capabilities
Course structure (course, module, lesson levels), lesson types, video hosting and captions, quizzes, file downloads, community, gamification or badges, drip or unlock rules, access and plans, drafts or hidden pages, duplicate or template pages, import or export, API, analytics.
## 2. Route (best first)
1. Native import or API (file import, SCORM, spreadsheet import, REST).
2. Browser automation in the owner's signed-in browser (web platforms).
3. Computer use on the owner's PC (desktop authoring tools), working on a COPY of the project file.
State the chosen route and why.
## 3. Widget map
| Lesson part | Platform element | Notes and limits |
|---|---|---|
| Lesson container | | |
| Video | | |
| Text version | | |
| Worksheet or file | | |
| Checkpoint or quiz | | |
| Case study | | |
| Progress or badge | | |
## 4. Build hidden
How to create pages or content that learners cannot see. How to confirm they are hidden (check as a test learner).
## 5. Publish
How to make a stage visible, and how to hide (not delete) the old content it replaces. Done only on the owner's word.
## 6. Rollback
How to undo a publish: re-hide the new, re-show the old. Where backups or copies live.
## 7. Limits
File sizes, bandwidth, one-video-per-page style limits, features not available, features fragile to automate.
## 8. Access and sign-in
Who signs in, how, test learner account. The agent never types credentials.
## 9. Verification log
| Date | What was checked | Evidence | Result |
|---|---|---|---|
