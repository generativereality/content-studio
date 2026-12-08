# Tool skills this one routes to, and where it overrides them

content-studio holds the process and the craft. For a tool's own mechanics, read that tool's skill
when it is installed. Where a tool skill's defaults conflict with the rules here, **this skill wins**,
because its rules protect the person (cost, consent, nothing going out). Those conflicts are listed
below.

| Tool skill | Use it for | Overrides from content-studio |
|---|---|---|
| `hyperframes` (+ `hyperframes-cli`, `hyperframes-registry`) | HTML-to-video: the render contract, motion craft, captions, the registry of ready-made blocks (transitions, titles, charts, maps). Search the registry before hand-building any named visual. | Telemetry off (`npx hyperframes telemetry disable` or `HYPERFRAMES_NO_TELEMETRY=1`); `init --skip-skills` so it doesn't write skills into the person's global folder; **never** its `publish`, `cloud`, `billing` or `feedback` commands, and no cloud render, without the person's yes; render only after the person picked (the pick in `review.md` replaces its own approval step) |
| `media-use` | sourcing media for a HyperFrames video: catalog music and images, logos (never redrawn), cutouts, colour treatments, transcripts | **Always show what a run cost** (it says never to); local and free first where quality is equal, not only when asked; no HeyGen-hosted generation of a real person |
| Design skills: a taste skill, an anti-slop reviewer (`impeccable`), design-engineering rules, a design-system library or extractor (`designlang`), a UX design process skill (`references/web-design.md` §0) | a site, a page, a brand identity: the starting system, the review, the tells, measuring references | load them before the first sketch; one already in the project's skills folder is loaded without asking; installing a missing one needs the person's yes and goes into the project's `.claude/skills/`, never the user's global folder; never `impeccable live`'s Apply, which starts an agent with permission checks off; a theme or palette a skill deals is checked against looking generic (`web-design.md` §6) like any other |
| `review-md` | rendering a markdown review page to one HTML file, or an artifact | media pages need `--allow-html` and `media-src 'self' file:` in the CSP, or `<video>`/`<audio>` are silently refused; verify a media page by decoding each embedded file, because an automation browser may load no audio |
| `browser-automation` | reading a place's rules and outliers in the person's signed-in browser; preparing a post in its form for the person to send; screen-recording a web app | read-only unless preparing a draft; never press post, send or submit |
| A personal voice skill or voice notes (whatever the person keeps) | their voice, their banned words, their lessons | it overrides `voice.md` wherever they differ |
| A strategy or growth skill (positioning, channels, bets) | what to say, to whom, where and why now | content-studio never overrides its decisions; it raises doubts in the brief |

## Scripts in this skill

The `.sh` scripts need bash: on Windows, run them from Git Bash (which Claude Code on Windows uses).
`spend.mjs` needs only Node.

| Script | What it does |
|---|---|
| `scripts/voice-sweep.sh <file>` | the mechanical machine-prose sweep: em dashes against paragraphs, short fragments, banned words, negative-parallel shapes, drumbeat lines. Exit 0 always; read the hits |
| `scripts/render-frames.sh <out-dir> <w> <h> <frame.html>…` | renders HTML frames to PNG with the installed Chrome/Chromium headless (macOS, Linux, Windows Git Bash) |
| `python3 scripts/safe-zones.py zones`, `overlay OUT.png`, `check DIR frame.png…` | the 9:16 safe zones of TikTok, YouTube Shorts and Instagram Reels (sourced, dated), a transparent 1080 × 1920 overlay of what any of them covers, and frames laid under it (`references/video.md` §Shorts checklist) |
| `scripts/spend.mjs add|total` | the per-piece spend ledger (`spend.jsonl` in the piece's folder) |
| `<ACE-Step>/.venv/bin/python scripts/music-takes.py --acestep <ACE-Step> --out <dir> --caption "…" --bpm N` | music takes to pick by ear (ACE-Step 1.5, SFT model at 50 steps), each measured: peak, clipping, loudness, holes, spectral flatness; always under the memory guard (`references/audio.md` § Music) |
| `python3 scripts/memory_guard.py [--max-gb 20] -- <command>` | runs any heavy local model job under a memory cap: refuses to start when memory or disk is short, kills the job above the cap, prints its peak. Use it for every local music, video or image model run |
