# A content calendar: planning it and having it reviewed

A content calendar is a month or a quarter of pieces for one feed: which series goes out on which day, in
which places, at what cadence. It fails less on the pieces than on the review. A month shown as one board
asks the person to approve twenty pieces they can't see, and a board drawn once goes stale the moment one
piece changes. Plan from the top down, review a week at a time, and draw every view of the calendar from
the pieces themselves.

The making of each piece follows `SKILL.md` and the medium's reference. This file covers the layer above
it: the order of approval, the one file the calendar lives in, the stages a piece moves through, and how
it is reviewed.

## 1. The strategy comes before the calendar

Never open with a schedule. The person first approves a **strategy page**, short enough to read in one
sitting:

- **the goal**, and the measures it is judged by;
- **the reader**: who the feed is for, and how aware they are;
- **the series**: each one a repeatable format with a name, a promise and an example;
- **the places**: which channels, and what each one rewards;
- **the cadence**: how many pieces a week, per place.

**Every line says what backs it:** *backed* (with the study or the outliers, linked and dated), *mixed*,
*against*, or *not researched*. A strategy shown without its evidence came back with "is it supported by
research?". A line that is not researched is fine if it says so; then the person decides whether to research
it before anything is made.

**Measure what the reader does, not what the product gets.** For an audience feed the measures are
the target group's follows, saves, shares and watch-through. Counting sign-ups for a feed meant to build
an audience was sent back: the person wanted the most value for the people watching, and relevant
followers. Sign-ups belong to the pieces whose brief asks for them.

## 2. Then the shape, then each piece

The approval runs in this order, and each step is its own question:

1. **The strategy** (above).
2. **The calendar's shape**: which series falls on which weekday, how many a week in each place, which
   weeks carry the longer pieces. It's a grid of series names, not of pieces.
3. **Each piece**, script first (§4).

Never ask for a month's approval in one tap. "Approve the month?" over twenty tiles can only be answered
with "yes, I suppose" or "no, all of it", and neither answer teaches anything.

**Cadence, dated facts (read 2026-12):** going from one post a week to two to five gives the big lift, and
more keeps helping a little. Buffer measured +17% views per post at 2–5 a week on TikTok (11.4M posts,
Oct 2025) and +12% reach with twice the follower growth at 3–5 a week on Instagram (2.1M posts, Aug 2025).
No study found a penalty for posting often; **a week with no posts is what hurts.** On LinkedIn each extra
post a week adds impressions, but a second post within 24 hours costs part of the first one's reach, so
space them. Most of these studies come from scheduling-tool companies and none splits results by niche:
treat the first month as the real test, and read the live studies before planning.

## 3. One manifest is the truth

The calendar lives in **one file**, the manifest: one entry per piece with its id, series, date, places,
stage, and the paths of its current script, cover and cut. For example, a dev tool's first month of
shorts:

```yaml
- id: s07
  series: one-minute-fix
  date: 2027-01-13
  places: [youtube-shorts, instagram-reels, tiktok]
  stage: storyboard
  script: s07/script-v3.md
  cover: s07/cover-v2.png        # 9:16, the real cover
  cut: null
  history:
    - v1: "sent back: the jump from line 3 to 4 didn't follow"
    - v2: "sent back: the cover showed the wrong subject"
  results: null
```

- **Every board, grid, gallery and month view is rendered from the manifest**, in the same run that
  changes a piece. Nothing is drawn by hand and kept. A calendar tile made once still showed an old
  thumbnail after its piece had a new one, and an overview drew landscape screenshots onto portrait
  pieces; both were pictures of the plan, not the plan.
- **Each tile shows the piece's real cover at its real ratio**, read from the path in the manifest. A
  vertical piece is drawn vertical.
- **One piece, one entry.** Moving a piece to another day is one edit in the manifest, then a re-render;
  never a second copy of the piece in another file.
- Keep the manifest as text next to the pieces (one folder per piece, as `SKILL.md` §Where work lives),
  so a diff shows exactly what changed between two reviews.

## 4. The stages of a piece

Every piece moves through the same stages, and the manifest says where it is:

**idea → script → storyboard → cut → approved → scheduled → out → results**

- **idea**: one line, the series and the hook template it will use.
- **script**: the words, in full, before anything is rendered. Each line says whose words it is (the
  person's, a source's, the studio's hook). A cover or a cut made before the script is approved gets made
  twice: a transition that didn't follow sent one film back two rounds after it had been rendered.
- **storyboard**: one frame per beat, as a contact sheet (`video.md` §The process).
- **cut**: the finished piece, at its real ratio, shown once with notes on timestamps (`review.md`).
- **approved**: the person said *use it* to this exact version.
- **scheduled** and **out**: the person set it to go (this skill never posts), and it went.
- **results**: its numbers at 24 hours and at 7 days, on its tile.

A piece goes back a stage when it's sent back; it never skips one. Each stage is reviewed on **that piece's
own page**:

- the cover at its real ratio, and the picture showing the subject the piece is about;
- the script in full, with whose words each line is;
- for video, the four-layer hook stack (what is said, the text on screen, what is shown, what is heard),
  each layer traced to its template and to the outlier it borrows from (`hooks.md`). Hooks without their
  research came back with "show me each hook and the research behind it";
- the voice or the film, playable on the page;
- **the earlier versions, and why each went back**, in the person's words. Keep every version; a new
  attempt is a new file, and the manifest's `history` says why the last one was not used.

**A script cut from a longer source keeps the source's order of argument.** When a piece is made from a
course chapter, an article or a talk, and one line jumps to the next, go back to the source for the
missing step before writing a bridge of your own. A bridge the studio wrote reads as a different voice, and
it was the line sent back.

## 5. Review a posting week at a time

- **One page per posting week**, with every piece on it whole: the five shorts and the carousel of that
  week, each with its cover, script, hook stack and player. A calendar page where only one piece could be
  watched could not approve the other nineteen.
- **One answer per piece**: *use it* or *send back with a note*. Not one answer for the batch: a week
  where four pieces are right and one is not should cost one remake, not five.
- **The week page is rendered from the manifest**, like everything else, so a piece remade on Tuesday is
  the new version on the page on Tuesday.
- Show the month as an overview for orientation only (the shape, the stages as colours, the real covers),
  never as the thing being approved.

## 6. A reserve before the first post

- **Before anything goes out**, the first week is fully approved and the second is made.
- **Then keep one to two weeks ahead**, approved and ready to schedule. A reserve is what keeps a holiday,
  an illness or a piece sent back three times from becoming the empty week that hurts the feed most.
- When the reserve drops under a week, say so first, before making anything new: the next question to the
  person is the week that refills it.

## 7. Results go back into the calendar

- Each piece's **24-hour and 7-day numbers** go on its tile, from the platform's own analytics, with the
  date they were read.
- After each month, write the **formula of the winners** into the house style (`SKILL.md` step 7), and
  the series that didn't earn its slot into the next month's shape. Plan the next month from both.

## Tools

Frame-level review tools (Frame.io, Filestage) take notes on a frame and keep versions of a film, and
calendar tools (Planable and the like) take comments and approvals on a schedule. None of them keeps a
script with whose words each line is, or hands the note back to whoever made the piece, and each needs every
unposted piece uploaded to it. Until a project has a review place that does, render one gallery per posting
week from the manifest (`review.md`) and keep the manifest as the truth.

## Checks

- The strategy was approved, with its evidence, before the shape; the shape before any piece.
- Every view of the calendar was rendered from the manifest in this run; no tile is a hand-made picture.
- Every tile shows the piece's current cover at its real ratio.
- Every piece under review has its own section with its script, hook stack, player and earlier versions.
- Every question is one answer per piece, for one week's pieces at most.
- The reserve is at least a week, or the first question says it isn't.
