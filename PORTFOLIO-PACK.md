# XRfolio "Best Portfolio of 2026" — Portfolio Pack

Prepared 2026-12-13. Deadline: **Dec 21, 2026 17:59 Beijing** (Dec 20 11:59 PM HST).
Rules: https://www.xrfolio.page/competition/2026/rules
You must create the account and build/publish yourself in the XRfolio builder
(automated entries are void). This pack makes that a ~30-minute copy-paste job.

## Room concept — "The Tower: Four Flights"

Creative vision (25%): You are not decorating a gallery; you are staffing a
control tower. The visitor lands in a sky-bridge gallery — a glass-walled
tower cab above a dusk runway — and each project is a **flight on your board**,
cleared in sequence. It is distinctive, it is true to your ATC degree, and it
turns four unrelated repos into one story: *I sequence complex systems so
nothing collides — aircraft, deadlines, 3D pipelines, learners.*

Buildable with templates/props (no custom 3D needed):
- Pick the brightest glass / sky / minimal-white template XRfolio offers.
  If there's a skybox/background choice: dusk gradient or sky. Avoid dark
  dungeon/club templates — hireability needs daylight clarity.
- Entrance wall = **the board**: headline + bio (below) + a big "NOW BOARDING
  — 4 FLIGHTS" line. This is the first thing judges screenshot.
- Four project stations in a gentle arc left→right, labelled like departures:
  `FLIGHT 01 · VRM-FORGE — CLEARED`, `FLIGHT 02 · RUNWAYLAB — CLEARED`,
  `FLIGHT 03 · QNX DEADLINE LENS — CLEARED`, `FLIGHT 04 · CODESTEPS — CLEARED`.
  Use the template's text panels / frames; keep one accent colour (runway
  amber or sky blue) for all four labels so it reads as one system.
- Props if available (use sparingly, max ~6): a plane, a globe, a desk/console,
  plants for the cab feel. If props cost/aren't free, skip them — labels and
  layout carry the concept. Do not buy anything; free plan is enough.
- Exit wall = contact + "Cleared for your team?" line. Community vote (10%)
  is won by a memorable first screen + a shareable link, so keep entrance
  uncluttered.

Presentation rules (20%): same panel size for all 4, same text structure,
one screenshot/image per project if the builder allows (use each repo's
README screenshot or a clean browser screenshot of the app/report), links on
every station, no walls of text — the write-ups below are already trimmed.

## Step-by-step builder instructions (~30 min)

1. (2 min) Go to xrfolio.page, create your free account yourself, verify email.
2. (3 min) Create a new portfolio; choose the glass/sky/minimal template.
   Name it: `The Tower — Four Flights` (or your name + that subtitle).
3. (5 min) Entrance: paste Headline, Role line, Bio, NOW BOARDING line.
4. (12 min) Add 4 project stations in the order below. For each: title =
   FLIGHT label, paste the write-up, add the GitHub link, add one image if easy.
5. (3 min) Exit/contact panel: paste contact block, fill in your real email.
6. (3 min) Preview as a visitor. Check: 4 projects visible, every link opens,
   no placeholder text left, text not overflowing panels (trim Bio first if so).
7. (2 min) Publish (public). Copy the public portfolio URL.
8. Then fill the entry form — see ENTRY-FORM.md. Do not edit the portfolio
   after the deadline until winners are announced (~Jan 5).

If the builder limits text per panel: keep Problem + Result + Link + AI line,
cut Process. If it limits projects to exactly 3 on free plan (rules say at
least 3), keep Flights 01–03 and mention CodeSteps in the Bio.

## Exact text to paste

### Headline
The Tower — Four Flights

### Role line
Air Traffic Control undergraduate → Supply Chain & Operations builder.
I sequence complex systems so nothing collides.

### Bio (hireability)
I'm a 28-year-old undergraduate in Air Traffic Control at China Civil
Aviation University, pivoting into supply chain and operations. ATC taught
me to think in queues, capacity, separation and deadlines; I now build the
tools that make those ideas visible — a runway capacity simulator, a
real-time deadline checker, an automated 3D-character pipeline, and a
debugging lab for beginners. Every project here is public, tested, and runs
offline or locally. I'm looking for supply-chain / operations roles and
internships where queueing, scheduling and honest measurement matter.
Cleared for your team?

### Contact (fill in before publishing)
Email: [YOUR EMAIL — fill in]
GitHub: https://github.com/wzdmn
Location: China · Open to supply-chain / operations opportunities

### NOW BOARDING line (entrance)
NOW BOARDING — 4 FLIGHTS · All public · All tested · Links on every gate

---

## Project write-ups (paste each as one station)

### FLIGHT 01 · VRM-FORGE — CLEARED
**Problem:** Making a usable VTuber/short-drama avatar from one illustration
normally means days of manual 3D work across several tools.
**My role:** Solo builder — pipeline design, automation, verification gates.
**Process:** One front-facing full-body image → AI 3D generation (Tripo) →
local Blender decimation (~1.48M → ~19.5k faces) → 65-joint Mixamo rig →
skirt/weight repair → mesh split → 6 expressions + MToon → spring bones →
VRM 1.0 export. Every step has an automatic checkpoint; failures stop with
a named step and reason, retries resume without re-charging.
**Result:** Full automatic run live-tested end to end: ~55 Tripo credits
(~¥3.85) and minutes per character, 6 characters in the local library,
four-side screenshot verification. Public MIT repo.
**Link:** https://github.com/wzdmn/vrm-forge
**AI disclosure:** AI tools generated a substantial part of the code and the
3D models (Tripo); I directed, integrated, tested and verified the pipeline.

### FLIGHT 02 · RUNWAYLAB — CLEARED
**Problem:** Why does a 10% busier airport feel twice as delayed? Queueing
theory is invisible until you can play with it.
**My role:** Solo builder — model, simulation, UI, tests. This is my ATC
degree turned into a tool.
**Process:** Seeded discrete-event simulation (Poisson arrivals/departures,
1–2 runways, separation/occupancy/wake headway rules, weather factor)
cross-checked against the analytic Allen–Cunneen / Erlang-C delay curve.
Five controls, five what-if scenarios (fog bank, peak bank, second runway…),
delay-vs-demand "hockey stick" chart, CSV export. No build step, offline.
**Result:** Default capacity ≈49.6 movements/hour; push demand past capacity
and the queue blows up exactly as the 1/(1−ρ) math predicts. 10 tests pass.
Educational model — honestly labelled not for operational planning.
**Link:** https://github.com/wzdmn/runwaylab-simulator
**AI disclosure:** AI tools generated a substantial part of the code; I
specified the ATC model, checked the math and verified the behaviour.

### FLIGHT 03 · QNX DEADLINE LENS — CLEARED
**Problem:** QNX gives great capture tools, but "did any thread miss its
deadline, by how much, and was a low-priority thread holding the lock?"
still means eyeballing timelines.
**My role:** Solo builder — parser, analysis, report, codelab.
**Process:** Host-side Python tool (stdlib only) that reads tracelogger /
System-Profiler-style CSV or slog2info-like text and reports per-thread
jitter, worst-case latency, deadline misses and suspected priority
inversion as one self-contained HTML report (inline SVG, no JS), with a
`--fail-on-miss` CI gate (exit 2).
**Result:** One command → a 30-second verdict you can attach to a bug report.
14 tests pass. Honesty box in the repo: samples are synthetic and labelled,
not run on QNX hardware — the tool analyses QNX 8.0 log formats.
**Link:** https://github.com/wzdmn/qnx-deadline-lens
**AI disclosure:** AI tools generated a substantial part of the code; I
directed the design and verified outputs against the test suite.

### FLIGHT 04 · CODESTEPS — CLEARED
**Problem:** Beginners practise writing code from a blank page, but real
programming is mostly debugging — reading a symptom and finding the root cause.
**My role:** Solo builder — challenge design, scoring, accessibility, tests.
**Process:** 14 hand-written JavaScript/Python bug challenges (off-by-one,
mutable defaults, `=` vs `===`, swallowed `await`, closure capture…), four
plausible fixes each, only one addresses the root cause. Transparent scoring
(hints cost points, like asking a senior), per-skill report across 6 areas,
full keyboard play and screen-reader support. One self-contained HTML file,
works offline from `file://`.
**Result:** A complete lab + 3-bug quick demo; 39 tests pass, exercising the
exact core script the browser runs.
**Link:** https://github.com/wzdmn/codesteps-debug-lab
**AI disclosure:** AI tools generated a substantial part of the code; I
designed the challenges/scoring and verified them with the test suite.

## Judging map (why this pack is shaped this way)
Technical 25% → tested, public, checkpointed pipelines with real numbers.
Creative 25% → tower/flights concept, one accent, entrance board.
Presentation 20% → identical station structure, tight copy, links everywhere.
Hireability 20% → bio leads with ATC→supply-chain pivot + explicit ask.
Community 10% → memorable first screen; share the public link after entering.
