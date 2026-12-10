# Video toolkit

Free tools first. Pay only for an upgrade the owner chooses.

## Record
- **Talking head and screen recording:** OBS Studio (free, Windows and Mac); or just a phone camera (landscape, near a window, a quiet room, phone on a stack of books).

## Edit and caption
- **Editing:** CapCut free tier, or DaVinci Resolve (free).
- **Captions:** CapCut auto-captions, or Whisper (open source speech-to-text). Always read captions through once; auto-captions make mistakes.

## Animated or programmatic explainers (built by the AI)
- **HyperFrames** (HTML-to-video framework by HeyGen): the agent writes HTML, previews it, and renders an MP4. Per its README and docs it needs Node.js 22 or later and FFmpeg. Basic flow:
  ```
  npx hyperframes init my-video
  cd my-video
  npx hyperframes preview     # live preview in a browser
  npx hyperframes render      # output an MP4
  ```
  `npx hyperframes doctor` checks the setup (verified 2026-12-10 against the package README).
- **Claude Code users** can install HyperFrames agent skills: `npx hyperframes skills update` or `npx skills add heygen-com/hyperframes` (choose Core Skills), or the HyperFrames plugin for Claude Code. Source: https://hyperframes.heygen.com/quickstart . Restart the agent after installing.
- **Motion:** GSAP, Lottie and plain CSS animations, all of which can sit inside a HyperFrames page.

## Voice
- **edge-tts** (free). It is what `tools/briefing.py` uses. The text is sent to Microsoft's speech service, so never include private data.
- **Paid upgrade only:** ElevenLabs, if the owner wants a more natural or cloned voice.

## What the AI needs installed
| Need | Windows | Mac | Check |
|---|---|---|---|
| Python 3 | `winget install -e --id Python.Python.3.12` | `brew install python` | `python --version` |
| edge-tts | `python -m pip install --user edge-tts` | `python3 -m pip install --user edge-tts` | `edge-tts --version` |
| Node.js 22.19+ | `winget install -e --id OpenJS.NodeJS.LTS` (verified 2026-12-10; LTS was v26) | `brew install node` (check `node -v` shows 22.19 or later) | `node -v` |
| FFmpeg | `winget install -e --id Gyan.FFmpeg` | `brew install ffmpeg` | `ffmpeg -version` |
| HyperFrames CLI | none; runs through `npx` (needs Node) | same | `npx hyperframes --help` (package verified 2026-12-10: needs Node 22.19+) |
Open a new terminal after installing so the PATH updates. Homebrew itself: https://brew.sh .

## Recipe: from video-brief.md to a video
Start from the lesson's `video-brief.md` and `script-outline.md` (see `examples/mini-course/`). The brief says the one outcome, length, shots and on-screen text.

**(a) A recording script for the owner**
1. Write the full spoken script from the outline: short sentences, one idea per paragraph, the one action named at the start and end.
2. Add a shot list: what is on camera, what is on screen, where captions or text overlays go.
3. Add a 5-line checklist (light, sound, one take per section, say the title, check captions).
4. Offer a spoken sample with `tools/briefing.py` so the owner hears the pacing.
5. The owner records with OBS or a phone, edits in CapCut or Resolve, adds captions, and checks the video against the text version.

**(b) A HyperFrames explainer with voice-over and captions**
1. Write the narration script (under about 150 words per minute of video).
2. Generate the voice: `python tools/briefing.py narration.md --out media/lesson-01.mp3`.
3. `npx hyperframes init lesson-01`; build scenes in HTML, one scene per script paragraph, timed to the audio; add simple GSAP or CSS motion.
4. Add captions from the script text timed to the audio (or run Whisper on the mp3 for timings, VERIFY).
5. `npx hyperframes preview`, check it, then `npx hyperframes render`.
6. Save to `media/` (not Git). The owner checks the video against the text version before it is used.

## Quick-start walkthrough
`docs/quick-start-walkthrough.md` is a 2-minute narration of how the system works. The audio is `briefings/quick-start-walkthrough.mp3`. A HyperFrames video version can be made from it later using recipe (b).
