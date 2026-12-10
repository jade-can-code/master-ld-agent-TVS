# Blueprint format (house standard)

Every course is mapped in one Excel blueprint before anything is built. Make a blank one with:

```
python tools/make_blueprint_template.py --modules 8 --platform <your platform> --out project/blueprint.xlsx
```

Blank copy: `templates/blueprint-template.xlsx`.

## Tabs
| Tab | What goes in it |
|---|---|
| How to use | Short guide for the owner and team. |
| Outline | Course information (name, code, instructors, learner hours, designer, target platform, launch date, description), key behaviours of graduates (KB1-5), course outcomes (CO1-5), assessment plan, grading or completion scheme, and the module list. |
| M0 ... Mn | One tab per module. Module summary (written to the learner), module outcomes (MO1-4, each tagged to a CO), then one row per page or activity. |
| Non-Module Items | Home page, syllabus, glossary, help, certificates, community spaces. |
| Course Summary | Adds up automatically: items, minutes, media and approvals per module; time split by activity type, Merrill principle and modality. |
| Media Summary | New media items by production status per module, and original video minutes. |
| KEY | The dropdown options and what each means. Add options here. |
| Materials for Copyright | Third-party materials and paid tools, with licence or permission. |

## Lean view
Module tabs open showing 8 columns: unit, title, what the learner does, interaction, Bloom level, minutes, your decision and your notes. All other columns are kept but folded (Excel column groups); click the + above the columns to open them. The owner reviews lean; the builder uses the detail.

## Module row columns
Unit | Subsection / unit title | Short description | Suggested instructional modality | **Interaction (element, job, where)** | Graded? | New media Y/N | Learner effort (mins) | Media duration (mins) | Type of activity | Module outcome | **Bloom level** | Merrill's principle | Authoring documents | Additional resources | Status | Who's responsible | Due date | **Platform build (what goes where)** | **Your decision** | **Your notes**

- **Type of activity:** Content Delivery, Interactivity - Ungraded Practice, Assessment - Summative (graded), Live Session.
- **Bloom level (revised Bloom's Taxonomy):** Remember, Understand, Apply, Analyse, Evaluate, Create. It sets the depth of each outcome and lesson. Course outcomes (Outline) and module outcomes also carry a Bloom level.
- **Merrill's First Principles:** Task/Problem-Centered, Activation, Demonstration, Application, Integration.
- **Modality:** text, video, audio, infographic, accordion or tabs, slides, dropdown self-check, flip cards, quiz, branching scenario, custom interactive, worksheet, case study, discussion, live session and more. Platform items are added with `--platform` and confirmed in the first-run checks.
- **Status:** from Not started, then drafting, review and QA, to Approved to build, Built (hidden), Final review in platform and Published (or Archived).

## Rules Mags follows
1. **Frameworks:** Bloom's Taxonomy for outcomes (each course, module and lesson outcome gets one level and one measurable verb, and its checkpoint must test that level; Remember and Understand are stepping stones only). Merrill's First Principles for lesson flow (problem, activate, demonstrate, apply, integrate). QA checks both.
1b. **Fill the blueprint from the brief and the "Definition of good".** Every row has a module outcome, and every module outcome maps to a course outcome.
2. **"Interaction"** names 1-2 light, purposeful elements per lesson (accordion, tabs, flip cards, hotspot image, drag-and-drop sort with a tap fallback, choose-your-reply scenario, quiz, progress/badges), each with its job and place on the page. At most one new type per lesson; phone-friendly; plain-text fallback; custom-code elements tested on a hidden page first. No decoration-only interactions.
3. **"Platform build" says exactly what gets built where:** the page, widget or block, where the video, quiz or interactive goes, and any custom code. The owner sees this before any build.
4. **Cognitive load:** one practical outcome per lesson, small pages, practice after content, and short media. Course Summary should show real practice time, not only content.
5. **Approval gate:** the owner marks rows Approve, Change or Question. Only Approve rows are built, as hidden or draft items. Build one module, or part of one, at a time. Publish only on the owner's word.
6. **Status** is updated as items move, so the summaries show progress.
7. **Rebuilding the file must keep the owner's decisions and notes.** Save a backup first.
