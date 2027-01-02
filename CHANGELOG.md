# Changelog

All notable changes to Usage Metering Engineer Agent are listed here. Versions follow semantic versioning.

## v0.6.3

- Fixed: on Python 3.9 to 3.11, `token_meter.py timeline --root <folder> <run>` stopped with "unrecognized arguments" when the run name came after an option. Any order works now, on every Python.

## v0.6.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.1

- The page has a new title: "Usage Metering Engineer: know what each AI agent run really costs". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.0

- New: `token_meter.py timeline` takes one run apart minute by minute. It prints the five dearest calls with time, context and what came
  before each (a break, a large tool result with its file, a compaction, a long answer) and the call before which a fresh start
  would have saved most. Without a name it takes the dearest run.
- Changed: one run is now this agent's one job. `why`, `runs`, `daily` and `tags` stay.
- One line says which of the three token agents to open for which question.

## v0.5.0

- New: `token_meter.py why` takes the dearest runs apart. Every dollar is booked to one of five causes, with compactions, files
  read again, the largest tool result and one change per run.
- New: `scripts/prices.json`, Claude list prices read on 31 Dec 2026. You no longer need your own price sheet to start.
- The compaction check now exists in the script. Earlier versions described it, but no code did it.
- Fixed: when one request was logged on several lines, the first, partial output count was kept. The last one counts now.
- Fixed: a resumed session that copied earlier lines into a second file was counted twice.
- Fixed: a price sheet with other key names (`input` for `input_new`) or a missing price counted that kind of token as free and
  still said "calls with no price: 0". Both sets of names work now and a missing price is refused.
- Fixed: a second `--ledger` run on the same day kept the first half-day numbers. The row is updated now and the period carries
  the real last day. Old rows that end in `..now` hold the numbers of their first run: delete them and run that period again.
- Fixed: an empty folder or a period without calls printed an empty table and ended as fine. It is exit code 2 now.
- `--ledger` refuses a CSV file that is not a ledger.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `usage-metering-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
