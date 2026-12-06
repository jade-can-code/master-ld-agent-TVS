# Platform adapter: Articulate Rise 360 (route outline, VERIFY)

Status: OUTLINE. Every claim marked VERIFY must be confirmed against Articulate's current help pages and a test course before use.

## Routes to evaluate (best first)
1. Import: VERIFY whether Rise can import content (for example from a document or outline) and whether Storyline blocks or SCORM can be embedded. Check current Articulate documentation.
2. Browser automation: Rise 360 runs in a web browser. The agent works in the owner's signed-in session (Claude in Chrome or ChatGPT agent mode) and builds a COPY of a course in draft. VERIFY which blocks can be filled reliably (text, image, video, accordion, knowledge check, quiz). Drag and drop may be fragile.
3. Export route: VERIFY exports to SCORM or xAPI for the owner's LMS. Publishing to a review link is a publish action and needs the owner's word.

## Open questions (VERIFY)
- Is there an API or bulk import? Is a lesson template or block library reusable?
- How does draft versus published work? Who has review links?
- Captions and alt text support per block.
- Version history and rollback.

## Widget map (draft; VERIFY)
Lesson = lesson. Video = video block. Text version = text block. Worksheet = attachment block. Checkpoint = knowledge check block or quiz. Case study = text or storytelling block.

## Safety
Build in a duplicate. Never edit the owner's live course. Review link and publish only on the owner's word.
Complete `_new-platform-checklist.md` before building.
