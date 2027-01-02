"""One run minute by minute. Invented logs only."""
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_why_and_safe as base  # noqa: E402

ev, run, ROOT = base.ev, base.run, base.ROOT


def use(tool, id_, path=None):
    return {"type": "tool_use", "id": id_, "name": tool, "input": {"file_path": path} if path else {"command": "secret-command"}}


def result(id_, size):
    return {"message": {"content": [{"type": "tool_result", "tool_use_id": id_, "content": "x" * size * 4}]}}


def tl(events, *more, name="run-a"):
    with tempfile.TemporaryDirectory() as t:
        pathlib.Path(t, name + ".jsonl").write_text("\n".join(json.dumps(e) for e in events))
        return run("timeline", "--root", t, *more)


def test_break_large_file_and_long_answer_are_named():
    code, out, _ = tl([ev("1", 100, 0, write=30000), ev("2", 100, 1, write=500, read=30000, content=[use("Read", "r", "/w/app/big.py")]), result("r", 25000),
                       ev("3", 100, 2, write=25000, read=30500), ev("4", 100, 122, write=56000, read=0), ev("5", 9000, 123, write=100, read=56000)])
    assert code == 0 and "Read big.py gave 25.0k" in out and "after a break of 120 minutes" in out and "a long answer: 9.0k" in out
    assert "secret-command" not in out and "/w/app" not in out


def test_a_break_at_zero_tokens_lost_is_not_called_a_rebuild():
    out = tl([ev("1", 10, 0, write=30000), ev("2", 10, 200, write=20000, read=30000)])[1]
    assert "second time" not in out


def test_fresh_start_is_found_and_not_offered_for_a_short_run():
    long = [ev(str(i), 50, i, write=30000 if i == 0 else 4000, read=0 if i == 0 else 26000 + 4000 * i) for i in range(100)]
    out = tl(long)[1]
    assert "WHERE A FRESH START PAID MOST: before call" in out and "No single call did it" in out
    assert "nowhere, it would have saved under 5%" in tl(long[:6])[1] and "nowhere" in tl(long[:1])[1]


def test_saving_is_the_sum_by_hand():
    import token_meter as T
    row = {"input_new": 0, "cache_write": 5, "cache_write_1h": 8, "cache_read": 1, "output": 0}
    calls = [{"ctx": c, "cread": r, "cwrite": c - r, "w1h": 0, "new": 0, "row": row, "cost": 0.001} for c, r in ((10000, 0), (100000, 10000), (100000, 100000), (100000, 100000))]
    cut, saved = T.best_cut({"calls": calls, "compactions": []})
    assert cut == 2 and abs(saved - (2 * 85000 * 1 - 15000 * 5) / 1e6) < 1e-12


def test_names_and_errors():
    log = [ev("1", 10, 0, write=30000), ev("2", 10, 1, write=10, read=30000)]
    assert tl(log, "run")[0] == 0
    code, out, err = tl(log, "zzz")
    assert code == 2 and not out and "0 runs start with zzz" in err
    assert run("why", "run-a", "--root", str(ROOT / "examples/why"))[0] == 2
    assert "3 runs start with run-" in run("timeline", "run-", "--root", str(ROOT / "examples/why"))[2]
    with tempfile.TemporaryDirectory() as t:
        assert run("timeline", "--root", t)[0] == 2
    assert tl([ev("1", 10, 0, write=30000, model="other-1")])[0] == 2


def test_one_call_logged_on_two_lines_keeps_what_came_before():
    out = tl([ev("1", 10, 0, write=30000, content=[use("Bash", "b")]), result("b", 40000), ev("2", 2, 1, write=40000, read=30000), ev("2", 900, 1, write=40000, read=30000)])[1]
    assert "Bash gave 40.0k" in out and "2 calls" in out


def test_worked_example_shows_what_the_script_prints():
    page = (ROOT / "skills/usage-metering-engineer-agent/references/worked-example.md").read_text()
    for name in ("run-inbox", "run-build"):
        assert run("timeline", name, "--root", str(ROOT / "examples/why"))[1].rstrip() in page


def test_run_name_after_an_option_on_every_python():
    # Python 3.9 to 3.11 refused `timeline --root T run` with "unrecognized arguments" (v0.6.2 on the 3.9 check).
    log = [ev("1", 10, 0, write=30000), ev("2", 10, 1, write=10, read=30000)]
    try:
        after, first = tl(log, "run-a"), None
        with tempfile.TemporaryDirectory() as t:
            pathlib.Path(t, "run-a.jsonl").write_text("\n".join(json.dumps(e) for e in log))
            first = run("timeline", "run-a", "--root", t)
    except SystemExit as exc:
        raise AssertionError(f"the arguments were refused: exit {exc.code}")
    assert after[0] == 0 and after == first, (after, first)
