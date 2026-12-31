<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Usage Metering Engineer Agent: See when an agent run got expensive and what came right before. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Usage Metering Engineer: know what each AI agent run really costs

AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>See when an agent run got expensive and what came right before.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/usage-metering-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of token_meter.py on an invented log: three breaks of 100 minutes were the dearest moments of one run." width="100%"></picture></p>

</div>

**Usage Metering Engineer Agent** (job title: Usage Metering Engineer) is a free, open-source AI agent skill. It takes one expensive agent run apart: the minute it went wrong, what came right before and where a fresh start would have paid, never printing message text. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>What each run paid for</h3>

<img align="right" src="assets/row-1.svg" alt="What each run paid for: a captured run" width="470">

Every dollar of a dear run is booked to one of five causes, with one change to make.

<br clear="all">

<h3>The run over your line is marked</h3>

<img align="right" src="assets/row-2.svg" alt="The run over your line is marked: a captured run" width="470">

You set the peak context to watch for, and any run at or above it is marked in the list.

<br clear="all">

<h3>Are your launches tagged?</h3>

<img align="right" src="assets/row-3.svg" alt="Are your launches tagged?: a captured run" width="470">

It counts how many launches carry a task tag, so untagged work cannot hide in a total.

<br clear="all">

<h3>A cost estimate, labelled as one</h3>

<img align="right" src="assets/row-4.svg" alt="A cost estimate, labelled as one: quoted from the worked example" width="470">

Cost comes from a dated list price or your own sheet and is always called an estimate.

<br clear="all">

**What it won't do:** why a week cost more (use the [Token Usage Analyst Agent](https://github.com/bhaweshtibrewal/token-usage-analyst-agent)) or ranking what to save across everything (use the [Token Optimization Lead Agent](https://github.com/bhaweshtibrewal/token-optimization-lead-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**That run cost five times what you expected. When did it go wrong?** One command, on the log you already have:

```text
$ python3 scripts/token_meter.py timeline run-inbox
DEAREST CALLS
  call   33   2 Sep 14:30  $1.14  context  142.0k  138.5k tokens written to the cache a second time, after a break of 100 minutes
  call   23   2 Sep 12:23  $0.86  context  107.0k  103.5k tokens written to the cache a second time, after a break of 100 minutes
  call   13   2 Sep 10:16  $0.58  context   72.0k  68.5k tokens written to the cache a second time, after a break of 100 minutes

WHERE A FRESH START PAID MOST: before call 23 at 12:23, with 103.5k tokens in the session. State in a file, clear, go on: about $1.04 less (21%)
```

Shortened, from the invented logs in `examples/why`. The saving is an upper guess: a fresh session may have to open files again.

**Which of the three?** What to save first over everything: [Token Optimization Lead](https://github.com/bhaweshtibrewal/token-optimization-lead-agent). Why this week cost
more than the last: [Token Usage Analyst](https://github.com/bhaweshtibrewal/token-usage-analyst-agent). What happened inside one run:
[Usage Metering Engineer](https://github.com/bhaweshtibrewal/usage-metering-engineer-agent).

**Which runs were dear, and what for?**

```text
$ python3 scripts/token_meter.py why
1. run-build [csv-export] about $10.82, 66% of all | 150 calls, largest context 377.2k
   paid for: reading it all again 49%, adding new text 32%, writing answers 17%, loading the start 2%
   seen: 1 compactions, the largest at 377.2k; read more than once: export.py 4 times
   change: a checkpoint: save state in a file, clear and go on from the file

2. run-inbox [untagged] about $4.83, 30% of all | 40 calls, largest context 166.5k
   paid for: paying twice for a cold cache 52%, adding new text 23%, reading it all again 14%, ...
   seen: cache rebuilt 3 times
   change: clear before a break and choose model and effort at the start
```

From the invented logs in `examples/why`. Every dollar is booked to one of five causes, at a dated list price. It reads
Claude Code logs, prints counts only and changes nothing. It cannot see pictures or whether a run was needed.

1. **Takes one run apart** (`timeline`): the five dearest calls, what came before each and where a fresh start would have paid.
   **Ranks the dearest runs** (`why`): five causes that add up to 100%, what was seen and one change per run.
2. Ships Claude list prices with the date they were read. Your own sheet works too (`--prices`). It is always an estimate.
3. Counts each model request once, also when the log repeats it or a resumed session copied it.
4. Reports calls, peak context and the four token types (new input, cache-write input, cache-read input, output) per run, per day
   or per task tag.
5. Shows compactions with the size before each, files read more than once and the largest tool result.
6. Counts agent launches with and without a `[task:<id>]` tag.
7. Keeps an optional CSV ledger. A row for the same period is updated, never doubled.
8. Prints numbers, ids and file names without their folder. It never prints message text and never changes a log.

**Supported logs:** JSON Lines with a `message.usage` block (`input_tokens`, `cache_creation_input_tokens`,
`cache_read_input_tokens`, `output_tokens`), as Claude Code session transcripts write. Other formats are untested;
lines that do not match are skipped and counted. When nothing was read it says so and ends with exit code 2.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/usage-metering-engineer-agent
cd usage-metering-engineer-agent/examples
python3 -I ../skills/usage-metering-engineer-agent/scripts/token_meter.py timeline run-inbox --root why/ | tail -n +4
python3 -I ../skills/usage-metering-engineer-agent/scripts/token_meter.py why --root why/ | sed -n 3,6p
python3 -I ../skills/usage-metering-engineer-agent/scripts/token_meter.py runs --root logs/ | cut -d'|' -f1,6
python3 -I ../skills/usage-metering-engineer-agent/scripts/token_meter.py tags --root logs/ | grep launches
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/usage-metering-engineer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add usage-metering-engineer -- npx -y bhaweshtibrewal-crew --only usage-metering-engineer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get the dearest run taken apart first, before any question. Then the skill reads `.crew/profile.md` (shared by every crew member) and
`.crew/usage-metering-engineer-agent.md` if they exist and asks at most 2 short questions with defaults: your time zone and your own
prices, if you have any. Skip any question, or say "reconfigure" later. No secrets are stored, only environment variable
names.

## How it works

1. The skill is one folder: `skills/usage-metering-engineer-agent/SKILL.md`, the read-only script `scripts/token_meter.py` and four reference files.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one Python script (standard library, no network). It writes nothing except a ledger you ask for: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Every figure comes from a command you ran, with the command beside it. Never invent one.
- Never print, quote or summarise message text, tool inputs or tool results. They can hold keys and private data.
- Never edit, move or delete a log.
- Money is an estimate at list price with its date (`scripts/prices.json`, read 31 Dec 2026) or from the person's own sheet (`--prices`). Never call it a bill.
- One change per run, then the same command again.
- Untagged work is reported as a gap, never guessed into a task.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Why was that run so expensive?"
- "Which agent runs cost the most this week?"
- "How big does context get before a run ends?"
- "Did my new setup help?"
- "What did this feature cost over all its runs?"
- "Are my sub-agent launches tagged so I can tell tasks apart?"

## Example prompts

```text
Take my five dearest runs of the last 7 days apart and give me one change for each.
Compare the week before and after I shortened CLAUDE.md. Same number of days.
What did the task csv-export cost so far, at list price?
Which runs went past 150k tokens this week?
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Usage Metering Engineer Agent is one folder in the open Agent Skills format (`skills/usage-metering-engineer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install usage-metering-engineer-agent@bhaweshtibrewal` or copy `skills/usage-metering-engineer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/usage-metering-engineer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/usage-metering-engineer-agent
mkdir -p ~/.agents/skills && cp -R usage-metering-engineer-agent/skills/usage-metering-engineer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Usage Metering Engineer Agent?

Usage Metering Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It reads coding agent session logs and reports calls, peak context and the four token types per run, per day and per task tag, never printing message text.

### Is Usage Metering Engineer Agent a Claude skill?

Yes. Usage Metering Engineer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Usage Metering Engineer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Usage Metering Engineer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/usage-metering-engineer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Usage Metering Engineer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Usage Metering Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/usage-metering-engineer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Usage Metering Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install usage-metering-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/usage-metering-engineer-agent
/plugin install usage-metering-engineer-agent@usage-metering-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/usage-metering-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/usage-metering-engineer-agent
cp -R usage-metering-engineer-agent/skills/usage-metering-engineer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/usage-metering-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/usage-metering-engineer-agent/SKILL.md       the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/usage-metering-engineer-agent/scripts/token_meter.py   the meter (runs, daily, tags; optional ledger)
skills/usage-metering-engineer-agent/references/              counting rules, reading the report, task tags
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/usage-metering-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/usage-metering-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Usage%20Metering%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/usage-metering-engineer-agent/edit/main/skills/usage-metering-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Usage Metering Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
