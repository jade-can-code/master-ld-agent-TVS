# Platform adapter: Simvoly (generic)

Status: features only, taken from public Simvoly product and help pages. Every item is VERIFY until the auditor confirms it in the owner's own account during onboarding. No owner site details belong in this file.

## 1. Capabilities (VERIFY each in the owner's account)
- Community or course area with groups of pages; a course is a page group and a lesson is a page. Nesting depth: VERIFY.
- Access rules: open, logged in, members of a group, payment required, inherit. Per area, group or page. VERIFY.
- Pages can be set hidden or unpublished. VERIFY.
- Duplicate a page; page templates. VERIFY.
- Widgets: video, text, button, accordion, image, file download, quiz or survey, code or embed, discussion. VERIFY list.
- Video hosting with captions per video. VERIFY.
- File manager for uploads. VERIFY.
- Quizzes with scoring. VERIFY.
- Content availability or drip rules. VERIFY.
- REST API and webhooks exist; not used by this system unless the owner approves. Do not open the API key area.

## 2. Route
Browser automation in the owner's signed-in browser (Claude in Chrome, or ChatGPT agent mode). No native import is assumed. Adding widgets by drag and drop is fragile, so build ONE template page, get it approved, then duplicate it per lesson and fill the text, video and file slots.

## 3. Widget map
| Lesson part | Simvoly element |
|---|---|
| Lesson container | One page in the course page group |
| Video | Video widget with captions |
| Text version | Accordion or text block under the video |
| Worksheet | File download button |
| Checkpoint | Quiz widget or checklist block |
| Case study | Text block |
| Progress or badge | Code or embed widget, only if tested |

## 4. Build hidden
Create pages inside a NEW course group, set each page hidden, restrict access, and confirm with the test learner account that the pages do not appear. Never edit existing pages.

## 5. Publish
On the owner's word "publish stage N": unhide that stage's new pages, then hide (never delete) the old pages they replace.

## 6. Rollback
Re-hide the new pages, re-show the old pages. Pages were duplicated from a template, so a broken page is deleted ONLY if the agent made it and the owner agrees.

## 7. Limits (VERIFY)
Bandwidth and file size limits, drag-and-drop fragility, untested widgets such as code embeds for logged-in members. Test each on a hidden build-lab page first.

## 8. Never touch
Members, moderation, billing, plan or price settings, API keys and applications, other courses.

## 9. Verification log
Use the table in `_interface.md`.
