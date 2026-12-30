<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Usage Metering Engineer Agent: Calls, peak context and tokens per run, day and task tag. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Usage Metering Engineer Agent: AI agent skill

<h3>Find the agent run that came closest to the context limit, by name.</h3>

Works in Claude Code, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot.

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.0" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/usage-metering-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of token_meter.py on three small invented logs: one run is marked over its peak and two of four launches carry a task tag." width="100%"></picture></p>

</div>

**Usage Metering Engineer Agent** (job title: Usage Metering Engineer) is a free, open-source AI agent skill. It reads coding agent session logs and reports calls, peak context and the four token types per run, per day and per task tag, never printing message text. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The run over your line is marked</h3>

<img align="right" src="assets/row-1.svg" alt="The run over your line is marked: a captured run" width="470">

You set the peak context to watch for, and any run at or above it is marked in the list.

<br clear="all">

<h3>Are your launches tagged?</h3>

<img align="right" src="assets/row-2.svg" alt="Are your launches tagged?: a captured run" width="470">

It counts how many launches carry a task tag, so untagged work cannot hide in a total.

<br clear="all">

<h3>A cost estimate, labelled as one</h3>

<img align="right" src="assets/row-3.svg" alt="A cost estimate, labelled as one: quoted from the worked example" width="470">

Cost comes only from a price sheet you supply and is always called an estimate.

<br clear="all">

**What it won't do:** the weekly report (use the [Token Usage Analyst Agent](https://github.com/bhaweshtibrewal/token-usage-analyst-agent)) or setting limits (use the [Token Optimization Lead Agent](https://github.com/bhaweshtibrewal/token-optimization-lead-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. Reads JSON Lines session logs under a folder you choose (default `~/.claude/projects`).
2. Counts each model request once, even when the log repeats it per content block.
3. Reports calls, peak context and the four token types (new input, cache-write input, cache-read input, output) per run, per day
   or per task tag.
4. Counts agent launches with and without a `[task:<id>]` tag.
5. Optionally appends rows to a CSV ledger, skipping rows already there.
6. Prints numbers and ids only. It never prints message text and never changes a log.
7. Optionally adds an `est_cost` column from a price sheet you supply (`--prices`), clearly labelled as an estimate.
8. **Compaction check.** Flags any model that compacts far past its configured window.
9. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/usage-metering-engineer-agent.md`, detects what
   it can and asks at most 5 questions with defaults (never a secret, never over your edits).

**Supported logs:** JSON Lines with a `message.usage` block (`input_tokens`, `cache_creation_input_tokens`,
`cache_read_input_tokens`, `output_tokens`), as Claude Code session transcripts write. Other formats are untested;
lines that do not match are skipped and counted.

It is the meter. Token Usage Analyst Agent runs it weekly and writes the report. Token Optimization Lead Agent sets
the thresholds.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/usage-metering-engineer-agent
cd usage-metering-engineer-agent/examples
python3 -I ../skills/usage-metering-engineer-agent/scripts/token_meter.py runs --root logs/ --warn-peak 150000 | cut -d'|' -f1-3,6
python3 -I ../skills/usage-metering-engineer-agent/scripts/token_meter.py tags --root logs/ | cut -d'|' -f1-2,4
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

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/usage-metering-engineer-agent.md` (this role's answers). If they are missing it detects what it can from your
project, asks at most 5 short questions with a default for each and shows what it will save before saving it. Say
"skip" to use the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a
secret (only the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/usage-metering-engineer-agent/SKILL.md`, the read-only script `scripts/token_meter.py` and four reference files.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The script uses only the Python standard library. No binary, no background process, no network and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes. Every figure you report comes from a command you ran. Put the command
  beside the figure.
- Never print, quote or summarise transcript text, tool inputs or tool results. They can hold keys and private data.
- Never edit, move or delete a transcript.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Which of my agent runs used the most context this week?"
- "Show me tokens per day for the last month."
- "How many of my sub-agent launches are tagged?"
- "Start a usage ledger I can add to every Friday."
- "Roughly what did this week cost with my price sheet?"

## Example prompts

```text
Run the token meter on my agent logs since Monday and tell me the three biggest runs and why.

Show daily token use for this month in my time zone (+01:00) and add it to usage.csv.

Run the meter for last week with prices.json and show the estimated cost per task tag.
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
