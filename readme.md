<!--
  The name at the top is drawn from a real load test: scripts/render_hero.py.
  The table of releases is kept up to date by .github/workflows/update-releases.yml.
  How to change any of it: docs/CUSTOMIZE.md.
-->

<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/huntermacias/huntermacias/main/assets/requests-light-still.svg" />
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/huntermacias/huntermacias/main/assets/requests-dark-still.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/huntermacias/huntermacias/main/assets/requests-light.svg" />
  <img src="https://raw.githubusercontent.com/huntermacias/huntermacias/main/assets/requests-dark.svg" width="100%" alt="Hunter Macias, written in 12,220 dots. The dots fall into the chart of a load test, where a band of orange ones stands far above the rest, and then become the name again." />
</picture>

<sub>Every dot is one request from a real load test in Spikeproof, all 12,220 of them. The test passed. The orange ones are the thirty seconds that didn’t.</sub>

# I build software that notices when something you trusted stops being true

A load test can pass and still hide thirty bad seconds. A document can read perfectly and describe code that changed last week.

I’m Hunter, a software engineer in Seattle. I work on quality and performance at Costco Travel. On my own time I design and build two desktop apps, both about that gap.

**[Spikeproof](https://spikeproof.dev)** &nbsp;&nbsp; **[Tessalore](https://tessalore.app)** &nbsp;&nbsp; **[huntermacias.com](https://huntermacias.com)** &nbsp;&nbsp; **[Raiders Rundown](https://www.raidersrundown.com)** &nbsp;&nbsp; **[X](https://x.com/HunterMacias_)**

<br />

## Spikeproof

**A local-first workspace for performance engineering.** Draw the journey a user takes, load it with k6, and find the moment and the step where it went wrong.

<p>
<a href="https://spikeproof.dev">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/huntermacias/huntermacias/main/assets/spikeproof-still.webp" />
    <img src="https://raw.githubusercontent.com/huntermacias/huntermacias/main/assets/spikeproof.webp" width="100%" alt="A finished run in Spikeproof. It says: Passed. p95 was 39 ms over the run, and about 288 ms in its slowest window. A playhead moves through load, latency and virtual users, and p95 turns red in the slow stretch." />
  </picture>
</a>
</p>

New in 0.2.0-beta.3:

- **A run tells you how it ended.** It opens on the outcome in one sentence. Press Play to watch load, latency and users on one clock.
- **A failed browser flow says what happened.** Point at the button on the page, and the step finds it again.
- **You can see what your cache did.** Hit rate, calls and p95 from Splunk sit under the run’s own latency.
- **The installer is less than half the size.** On a Mac it went from 406 MB to 173 MB.

[Download for macOS or Windows](https://spikeproof.dev/download) &nbsp;&nbsp; [Take a recorded run apart in your browser](https://spikeproof.dev/#try) &nbsp;&nbsp; [Everything in beta 3](https://spikeproof.dev/whats-new)

<br />

## Tessalore

**The workspace that notices when your notes go out of date.** Link a sentence to the line of code that makes it true. When the code changes, the sentence is flagged until a person has looked.

<p>
<a href="https://tessalore.app">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/huntermacias/huntermacias/main/assets/tessalore-still.webp" />
    <img src="https://raw.githubusercontent.com/huntermacias/huntermacias/main/assets/tessalore.webp" width="100%" alt="A document in Tessalore. The sentence “It keeps 48 hours of readings” is linked to a line of code. The code changes from 48 to 24, the sentence is flagged, and one click brings it up to date." />
  </picture>
</a>
</p>

- **Try a number before you change it.** What if shows every figure and document that would move, and touches nothing until you say so.
- **See what stops with what.** Paste a list of services, or drop in Compose or Kubernetes files, and get a map that answers.
- **Your files stay yours.** In the Mac app everything is Markdown in a folder you own. There is no account to make.

[Download for Mac](https://tessalore.app/#download) &nbsp;&nbsp; [Try it in your browser](https://tessalore.app/try/)

<br />

## Decisions I’d defend

- **Nothing measured means no result.** If no journey finishes, Spikeproof won’t say passed, even when k6 counts the goal as met. A pipeline gets an exit code of its own for that.
- **Too little data gets no number.** Select a stretch with fewer than 40 timings and there is no p95 to misread.
- **Load tests stay out of production.** Spikeproof refuses to run load in an environment named like production.
- **An edit is not a check.** Rewording a sentence in Tessalore never marks it as verified. Only a person can do that.
- **Updates have to prove where they came from.** Tessalore installs one only if it is signed with my key.

## Latest releases

<!-- releases:start -->
| Released | App | Version |
| :--- | :--- | :--- |
| December 28, 2026 | Spikeproof | [0.2.0-beta.3](https://github.com/huntermacias/spikeproof-releases/releases/tag/v0.2.0-beta.3) |
| December 27, 2026 | Tessalore | [0.14.0](https://github.com/huntermacias/tessalore-releases/releases/tag/v0.14.0) |
| December 27, 2026 | Spikeproof | [0.2.0-beta.2](https://github.com/huntermacias/spikeproof-releases/releases/tag/v0.2.0-beta.2) |
| December 27, 2026 | Spikeproof | [0.2.0-beta.1](https://github.com/huntermacias/spikeproof-releases/releases/tag/v0.2.0-beta.1) |
| December 27, 2026 | Tessalore | [0.13.0](https://github.com/huntermacias/tessalore-releases/releases/tag/v0.13.0) |
<!-- releases:end -->

## Also

**[Raiders Rundown](https://www.raidersrundown.com)** is my independent Raiders site, with picks that are graded in public. The [source](https://github.com/huntermacias/raiders-blog) is open to read.

I’ve taught programming and still help students with Java, Arduino and robotics. Some of that is in [robotics-algo-java-course](https://github.com/huntermacias/robotics-algo-java-course).

**What I work with:** TypeScript, React, Next.js, Node.js and Electron. Java, Spring Boot, Python and SQL. k6, Playwright, Selenium, Pact and REST Assured. Jenkins, GitHub Actions, Azure DevOps and Splunk.

Found a bug, or have an idea? Open an issue for [Spikeproof](https://github.com/huntermacias/spikeproof-releases/issues) or [Tessalore](https://github.com/huntermacias/tessalore-releases/issues).
