# Worked examples

## A founder's three dearest runs

Invented: Acme Forms, one founder, two days, three runs. The logs are in `examples/why` of the repository.

```text
$ python3 scripts/token_meter.py why --root examples/why
3 dearest of 3 runs, about $16.27 of $16.27 at list price (prices.json, read 2026-12-31). An estimate, not a bill

1. run-build [csv-export] about $10.82, 66% of all | 150 calls, largest context 377.2k
   paid for: reading it all again 49%, adding new text 32%, writing answers 17%, loading the start 2%
   seen: 1 compactions, the largest at 377.2k; read more than once: export.py 4 times
   change: a checkpoint: save state in a file, clear and go on from the file

2. run-inbox [untagged] about $4.83, 30% of all | 40 calls, largest context 166.5k
   paid for: paying twice for a cold cache 52%, adding new text 23%, reading it all again 14%, writing answers 7%, loading the start 5%
   seen: cache rebuilt 3 times
   change: clear before a break and choose model and effort at the start

3. run-tests [csv-export] about $0.62, 4% of all | 14 calls, largest context 183.0k
   paid for: adding new text 68%, reading it all again 19%, writing answers 7%, loading the start 6%
   seen: largest tool result: Bash 12.0k
   change: less text in: the last 100 lines of a test run, a part of a file, a filter on a list

lines skipped (not in the supported format): 0
```

What the agent answers:

1. `run-build` is two thirds of the money. Half of that paid for sending the session again with each of 150 calls. It went on to
   377,200 tokens until it compacted by itself. Change: at 150,000 tokens, write the state to a file, clear and go on from the
   file.
2. `run-inbox` was open all day with three breaks of 100 minutes. After each one the whole session was written to the cache
   again. That is 52% of its cost. Change: clear before a break. Every mail is a new job anyway.
3. `run-tests` put a full test log into the session. At $0.62 it can wait.

Then the question the logs cannot answer: "Was the CSV export worth about $11.44?" That is $10.82 and $0.62, both tagged
`csv-export`.

## Company A's agent week

Invented numbers. Company A runs coding agents for 5 working days and wants to know where the tokens went.

### Commands

```bash
python3 -I scripts/token_meter.py runs --since 2026-03-02 --until 2026-03-06 --utc-offset +01:00 --warn-peak 150000
python3 -I scripts/token_meter.py tags --since 2026-03-02 --until 2026-03-06 --utc-offset +01:00 --prices prices.json
```

`prices.json` is Company A's own sheet with a `default` entry.

### Runs view (top 3 of 41)

```text
key | tag | models | runs | calls | peak_ctx | input_new | cache_write | cache_read | output | ctx_sum
run-7f2a (over peak) | report-export | sonnet | 1 | 212 | 171.4k | 88.0k | 402.1k | 14.2M | 61.3k | 14.7M
run-91c0 (over peak) | untagged | sonnet | 1 | 188 | 158.9k | 71.5k | 350.7k | 11.9M | 40.2k | 12.3M
run-3b18 | docs-refresh | haiku | 1 | 64 | 62.0k | 12.1k | 90.4k | 2.1M | 18.8k | 2.2M
lines skipped (not in the supported format): 0
```

### Tags view

```text
key | runs | calls | ... | est_cost
report-export | 6 | 690 | ... | ~4.80
docs-refresh | 3 | 150 | ... | ~0.61
untagged | 14 | 820 | ... | ~5.20
agent launches: 38 | tagged 24 | untagged 14
est_cost: an estimate from your price sheet, not a bill | calls with no price: 0
```

### Findings (at most three)

1. **Untagged launches: 14 of 38 (37 percent).** Over a quarter, so a finding. They hold the biggest estimated share.
   Change: tag every launch at the start of its description. Command: the tags view above.
2. **Two runs passed the 150k peak, both long (212 and 188 calls).** Change: checkpoint at about 40 calls with a hand-off
   note. Command: the runs view above.
3. **cache_read dwarfs input_new (14.2M vs 88.0k on the top run).** The cache works. The cost driver is length, not
   cache misses. No change needed. Command: the runs view above.

### Hand-off

The table and three findings go to Token Usage Analyst Agent for the weekly report. The untagged share goes to Agent
Fleet Dispatcher Agent. The estimate goes to Cloud Cost Controller Agent to compare with the real invoice.
