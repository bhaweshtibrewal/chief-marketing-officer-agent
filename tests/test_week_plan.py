import contextlib
import importlib.util
import io
import pathlib
import re
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
P = ROOT / "skills/chief-marketing-officer-agent/scripts/week_plan.py"
spec = importlib.util.spec_from_file_location("week_plan", P)
wp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wp)
HEAD = "week,channel,hours,visits,signups\n"


def run(text, *flags):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "l.csv")
        p.write_text(text, encoding="utf-8")
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                rc = wp.main([str(p), *(flags or ("--hours", "5", "--need", "3"))])
            except SystemExit as e:
                rc = e.code
    return rc, out.getvalue() + str(rc)


def test_empty_and_header_only():
    assert "no column named" in run("")[1] and "no weeks in it yet" in run(HEAD)[1]


def test_one_row_is_never_a_verdict_too_early():
    rc, said = run(HEAD + "2026-11-02,Forum,2,40,0\n")
    assert rc == 0 and "WAIT  Forum: 40 of the 100 visits" in said


def test_stop_keep_wait_and_slow():
    assert run(HEAD + "2026-11-02,A,1,100,0\n")[0] == 1  # 3 due, none came: e^-3 = 5.0%
    assert "KEEP  A" in run(HEAD + "2026-11-02,A,1,100,5\n")[1]
    assert "WAIT  A" in run(HEAD + "2026-11-02,A,1,100,2\n")[1]
    assert "SLOW  A" in run(HEAD + "2026-11-02,A,1,5,1\n")[1]
    assert "no visit yet" in run(HEAD + "2026-11-02,A,1,0,0\n")[1]


def test_comma_quote_and_thousands():
    rc, said = run(HEAD + '2026-11-02,"Forum, ""old"" one",2,"1,234.00",60\n')
    assert 'KEEP  Forum, "old" one: 4.9%' in said


def test_bad_rows_are_named():
    for row, word in (("02/11/2026,A,1,10,1", "is not a date"), ("2026-11-02,A,1,ten,1", "row 2, visits"), ("2026-11-02,A,1,3,9", "more sign-ups than visits"),
                      ("2026-11-02,A,1,30,1\n2026-11-02,a,1,30,1", "there twice"), ("2026-11-02,,1,30,1", "has no channel")):
        assert word in run(HEAD + row + "\n")[1], row
    assert "no column named signups" in run("week,channel,hours,visits\n2026-11-02,A,1,3\n")[1]
    assert run(HEAD + "2026-11-02,A,1,30,1\n", "--hours", "5", "--need", "0.03")[0] == 2


def test_the_plan_never_passes_the_hours():
    text = (ROOT / "examples/log.csv").read_text()
    for hours in ("0.5", "1", "2", "3.5", "5", "12"):
        said = run(text, "--hours", hours, "--need", "3")[1]
        used = sum(float(h) for h in re.findall(r"^  ([\d.]+) h  ", said, re.M))
        assert 0 < used <= float(hours), (hours, said)
        assert "Newsletter ad (" not in said and "LinkedIn posts (" not in said


def test_example_in_the_text_is_the_real_run():
    said = run((ROOT / "examples/log.csv").read_text())[1]
    shown = (P.parents[1] / "references/worked-example.md").read_text()
    for line in said.splitlines():
        if line.startswith(("KEEP", "WAIT", "SLOW", "STOP", "  ")):
            assert line in shown, line
