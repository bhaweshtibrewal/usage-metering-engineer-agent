"""The cause split and the counting mistakes that must not come back. Invented logs only."""
import contextlib
import csv
import io
import json
import os
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "usage-metering-engineer-agent" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import token_meter as T  # noqa: E402


def run(*args):
    o, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
        code = T.main(list(args))
    return code, o.getvalue(), e.getvalue()


def ev(req, out, minute=0, new=0, write=0, read=0, model="claude-opus-5-6", w1=0, content=()):
    return {"requestId": req, "timestamp": f"2026-09-01T{10 + minute // 60}:{minute % 60:02d}:00Z", "message": {
        "model": model, "content": list(content), "usage": {"input_tokens": new, "cache_creation_input_tokens": write,
            "cache_read_input_tokens": read, "output_tokens": out, "cache_creation": {"ephemeral_1h_input_tokens": w1}}}}


def logs(**files):
    d = tempfile.mkdtemp()
    for name, rows in files.items():
        (pathlib.Path(d) / (name + ".jsonl")).write_text("".join((x if isinstance(x, str) else json.dumps(x)) + "\n" for x in rows))
    return d


def rows(mode, root, *more):
    code, out, err = run(mode, "--root", root, "--json", *more)
    assert code == 0, err
    return json.loads(out)["rows"]


def test_last_usage_of_a_request_counts():
    r = rows("runs", logs(a=[ev("1", 2), ev("1", 900)]))[0]
    assert r["calls"] == 1 and r["output"] == 900


def test_copied_lines_of_a_resumed_session_count_once():
    d = logs(a=[ev("1", 5), ev("2", 5)], b=[ev("1", 5), ev("2", 5), ev("3", 5)])
    assert rows("daily", d)[0]["calls"] == 3 and rows("tags", d)[0]["calls"] == 3
    assert "copied lines left out (a resumed session): 2" in run("runs", "--root", d)[1]


def test_price_sheet_names_and_missing_prices():
    d = logs(a=[ev("1", 0, new=1_000_000, model="claude-sonnet-x")])
    p = pathlib.Path(tempfile.mkdtemp()) / "p.json"
    p.write_text(json.dumps({"sonnet": {"input": 3, "output": 15}}))
    code, _, err = run("daily", "--root", d, "--prices", str(p))
    assert code == 2 and "no price for cache_write" in err
    p.write_text(json.dumps({"sonnet": {"input": 3, "cache_write": 3.75, "cache_read": 0.3, "output": 15}}))
    assert rows("daily", d, "--prices", str(p))[0]["est_cost"] == 3.0


def test_ledger_updates_the_open_day():
    d = logs(a=[ev("1", 5)])
    ledger = pathlib.Path(tempfile.mkdtemp()) / "l.csv"
    run("runs", "--root", d, "--ledger", str(ledger))
    (pathlib.Path(d) / "a.jsonl").write_text(json.dumps(ev("1", 5)) + "\n" + json.dumps(ev("2", 7)) + "\n")
    _, _, err = run("runs", "--root", d, "--ledger", str(ledger))
    got = list(csv.reader(ledger.open()))
    assert len(got) == 2 and got[1][4] == "2" and "0 new row(s), 1 updated" in err and "now" not in got[1][0]


def test_ledger_refuses_another_file():
    p = pathlib.Path(tempfile.mkdtemp()) / "customers.csv"
    p.write_text("name,mail\nA,b\n")
    assert run("runs", "--root", logs(a=[ev("1", 5)]), "--ledger", str(p))[0] == 2 and p.read_text() == "name,mail\nA,b\n"


def test_nothing_read_is_never_ok():
    code, out, err = run("runs", "--root", tempfile.mkdtemp())
    assert code == 2 and not out and "0 files read" in err
    code, _, err = run("why", "--root", logs(a=["not json", ""]))
    assert code == 2 and "1 files read, no model call, 1 lines skipped" in err
    assert run("daily", "--root", logs(a=[ev("1", 5)]), "--since", "2030-01-01")[0] == 2


def test_odd_usage_values_do_not_crash():
    x = ev("1", 5)
    x["message"]["usage"]["input_tokens"] = "1,234.50"
    assert rows("runs", logs(a=[x]))[0]["output"] == 5


def test_every_dollar_has_one_cause():
    d = logs(a=[ev("1", 1000, 0, write=100_000, w1=100_000), ev("2", 1000, 5, read=100_000, write=10_000, w1=10_000),
                ev("3", 1000, 90, write=120_000, w1=120_000)])
    r = rows("why", d)[0]
    want = {"loading the start": 0.8, "reading it all again": 0.02, "adding new text": 0.08 + 0.08, "paying twice for a cold cache": 0.88,
            "writing answers": 0.06}
    total = sum(want.values())
    assert abs(r["est_cost"] - total) < 1e-6 and r["cache_rebuilt"] == 1
    assert all(abs(r["causes"][k] - v / total) < 0.001 for k, v in want.items()) and abs(sum(r["causes"].values()) - 1) < 0.003


def test_compaction_is_shown_and_is_not_a_cold_cache():
    d = logs(a=[ev("1", 1, write=300_000), {"type": "system", "subtype": "compact_boundary", "compactMetadata": {"preTokens": 300_000}},
                ev("2", 1, 1, write=250_000)])
    r = rows("why", d)[0]
    assert r["compactions"] == [300_000] and r["cache_rebuilt"] == 0


def test_unknown_model_is_refused_not_free():
    code, _, err = run("why", "--root", logs(a=[ev("1", 5, model="other-7")]))
    assert code == 2 and "no price for any model" in err
    assert "no price for 1 calls" in run("why", "--root", logs(a=[ev("1", 5, model="other-7"), ev("2", 5)]))[1]


def test_why_matches_the_worked_example_and_shows_no_text():
    code, out, _ = run("why", "--root", str(ROOT / "examples" / "why"))
    text = (SCRIPTS.parent / "references" / "worked-example.md").read_text()
    assert code == 0 and out.strip() in text and "/work" not in out and "npm test" not in out


def test_files_older_than_the_period_are_skipped():
    d = logs(old=[ev("1", 5)], new=[ev("2", 5)])
    os.utime(pathlib.Path(d) / "old.jsonl", (1e9, 1e9))
    assert len(rows("runs", d, "--since", "2026-08-31")) == 1 and len(rows("runs", d)) == 2
