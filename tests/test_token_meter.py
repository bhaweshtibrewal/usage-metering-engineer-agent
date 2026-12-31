"""Plain-assert tests for token_meter.py. Fixtures are invented and built in a temp folder."""
import contextlib
import csv
import io
import json
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "usage-metering-engineer-agent" / "scripts"))
import token_meter  # noqa: E402

# A canary built from pieces at run time, so no secret-shaped string sits in the repo.
CANARY = "-".join(["zz", "canary", "do", "not", "print", str(4 * 1111)])


def line(req, ts, fresh, cw, cr, out, text="hello", model="model-sonnet-x", tool=None):
    content = [{"type": "text", "text": text + " " + CANARY}]
    if tool:
        content.append({"type": "tool_use", "id": "t-" + req, "name": "Agent",
                        "input": {"description": tool, "prompt": CANARY}})
    return json.dumps({"requestId": req, "timestamp": ts, "message": {
        "id": "m-" + req, "model": model, "content": content,
        "usage": {"input_tokens": fresh, "cache_creation_input_tokens": cw,
                  "cache_read_input_tokens": cr, "output_tokens": out}}})


def build(root):
    proj = pathlib.Path(root) / "proj-a"
    proj.mkdir(parents=True)
    main = [
        line("r1", "2031-03-04T10:00:00Z", 100, 2000, 0, 50, tool="[task:fix-login] build the fix"),
        line("r1", "2031-03-04T10:00:00Z", 100, 2000, 0, 50),  # repeat of r1: same request, counts once
        line("r2", "2031-03-04T10:05:00Z", 30, 500, 2000, 40, tool="no tag here"),
        line("r3", "2031-03-05T23:50:00Z", 10, 0, 9000, 20),
    ]
    (proj / "sess1.jsonl").write_text("\n".join(main) + "\nnot json\n", encoding="utf-8")
    sub = proj / "sess1" / "subagents"
    sub.mkdir(parents=True)
    (sub / "agent-1.jsonl").write_text(line("s1", "2031-03-04T10:01:00Z", 5, 7000, 0, 300) + "\n", encoding="utf-8")
    (sub / "agent-1.meta.json").write_text(json.dumps({"description": "[task:fix-login] build the fix"}), encoding="utf-8")
    return root


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = token_meter.main(argv)
    return rc, out.getvalue(), err.getvalue()


def test_runs_dedupe_peak_and_no_text():
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        rc, out, err = run(["runs", "--root", tmp, "--json"])
        assert rc == 0
        assert CANARY not in out and CANARY not in err
        assert "hello" not in out
        rows = {r["key"]: r for r in json.loads(out)["rows"]}
        main = rows["sess1"]
        assert main["calls"] == 3, main
        assert main["peak_ctx"] == 9010
        assert main["ctx_sum"] == 2100 + 2530 + 9010
        assert main["output"] == 110
        assert rows["agent-1"]["tag"] == "fix-login"


def test_daily_cut_by_offset():
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        rc, out, _ = run(["daily", "--root", tmp, "--json", "--utc-offset", "+02:00"])
        days = {r["key"]: r for r in json.loads(out)["rows"]}
        assert rc == 0
        assert set(days) == {"2031-03-04", "2031-03-06"}, days
        assert days["2031-03-04"]["calls"] == 3


def test_tags_and_launch_coverage():
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        rc, out, _ = run(["tags", "--root", tmp])
        assert rc == 0
        assert "fix-login" in out and "untagged" in out
        assert "agent launches: 2 | tagged 1 | untagged 1" in out
        assert CANARY not in out


def test_window_filter():
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        rc, out, _ = run(["runs", "--root", tmp, "--json", "--since", "2031-03-05"])
        rows = {r["key"]: r for r in json.loads(out)["rows"]}
        assert rc == 0 and set(rows) == {"sess1"} and rows["sess1"]["calls"] == 1


def test_ledger_is_idempotent():
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        ledger = pathlib.Path(tmp) / "ledger.csv"
        run(["tags", "--root", tmp, "--ledger", str(ledger)])
        run(["tags", "--root", tmp, "--ledger", str(ledger)])
        rows = list(csv.reader(ledger.open(encoding="utf-8")))
        assert rows[0] == token_meter.LEDGER_HEAD
        assert len(rows) == 3, rows


def test_bad_inputs():
    rc, _, _ = run(["runs", "--root", "/nonexistent-folder-for-test"])
    assert rc == 2
    with tempfile.TemporaryDirectory() as tmp:
        rc, _, err = run(["runs", "--root", tmp, "--utc-offset", "5"])
        assert rc == 2 and "utc-offset" in err
    assert token_meter.safe_id("a b/c") == "a?b?c"
    assert token_meter.tag_of("  [task:ok-1] x") == "ok-1" and token_meter.tag_of("x [task:no]") is None


def test_price_sheet_adds_estimate():
    with tempfile.TemporaryDirectory() as root:
        build(root)
        sheet = pathlib.Path(root) / "prices.json"
        sheet.write_text(json.dumps({"default": {"input_new": 1, "cache_write": 1, "cache_read": 1, "output": 1}}))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = token_meter.main(["daily", "--root", root, "--json", "--prices", str(sheet)])
        assert code == 0
        doc = json.loads(buf.getvalue())
        assert doc["unpriced_calls"] == 0 and "not a bill" in doc["est_cost_note"]
        row = doc["rows"][0]
        expected = (row["input_new"] + row["cache_write"] + row["cache_read"] + row["output"]) / 1_000_000
        assert abs(row["est_cost"] - round(expected, 4)) < 1e-9
        assert CANARY not in buf.getvalue()


def test_price_sheet_unknown_family_is_counted():
    with tempfile.TemporaryDirectory() as root:
        build(root)
        sheet = pathlib.Path(root) / "prices.json"
        sheet.write_text(json.dumps({"nomatch": {"input_new": 1, "cache_write": 1, "cache_read": 1, "output": 2}}))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            token_meter.main(["runs", "--root", root, "--prices", str(sheet)])
        assert "calls with no price:" in buf.getvalue() and "est_cost" in buf.getvalue()


def test_bad_price_sheet_exits_2():
    with tempfile.TemporaryDirectory() as root:
        build(root)
        sheet = pathlib.Path(root) / "prices.json"
        sheet.write_text("[1, 2]")
        assert token_meter.main(["runs", "--root", root, "--prices", str(sheet)]) == 2


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_runs_with_no_crew_folder_and_reads_profile():
    import os
    def body(tmp):
        assert token_meter.load_profile(".crew/profile.md") == {}
        build(tmp)
        rc, out, _ = run(["daily", "--root", tmp, "--json"])
        assert rc == 0
        os.makedirs(".crew")
        with open(".crew/usage-metering-engineer-agent.md", "w") as fh:
            fh.write("context_warn_peak: 1,000\nutc_offset: +02:00\n")
        facts = token_meter.load_profile(".crew/profile.md")
        assert token_meter._pick(None, facts, "utc_offset", str, "+00:00") == "+02:00"
        rc2, out2, _ = run(["daily", "--root", tmp, "--json"])
        assert rc2 == 0
        assert set(r["key"] for r in json.loads(out2)["rows"]) == {"2031-03-04", "2031-03-06"}
    _in_empty_dir(body)
