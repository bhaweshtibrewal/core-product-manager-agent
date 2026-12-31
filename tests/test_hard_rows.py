import contextlib
import csv
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/core-product-manager-agent"
spec = importlib.util.spec_from_file_location("hard_rows", ROOT / "scripts/hard_rows.py")
hr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hr)


def check(change=None, raw=None, encoding="utf-8", delimiter=","):
    """Write the hard rows, let change(row) alter each one (None drops it), then compare."""
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t, "back.csv")
        if raw is not None:
            p.write_bytes(raw)
        else:
            rows = [hr.record(n) for n in hr.ROWS]
            rows = [r for r in (change(dict(r)) if change else r for r in rows) if r]
            with open(p, "w", encoding=encoding, newline="", errors="replace") as f:
                w = csv.DictWriter(f, hr.HEAD, delimiter=delimiter)
                w.writeheader()
                w.writerows(rows)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = hr.main(["check", str(p)])
        return code, buf.getvalue()


def line(out, n):
    return next(x for x in out.splitlines() if x.startswith(f"  {n:02d} "))


def safe(r):
    for k in ("name", "note"):
        if r[k][:1] in "=@":
            r[k] = "\t" + r[k]
    return r


def test_a_clean_round_trip_is_ok_only_when_formulas_are_made_safe():
    assert check(safe)[0] == 0
    code, out = check()
    assert code == 1 and "CHANGED" in line(out, 13) and out.count("CHANGED") == 2


def test_each_loss_is_named():
    def lose(r):
        r = safe(r)
        r["phone"] = r["phone"].lstrip("0")
        r["amount"] = "" if r["amount"] == "0" else r["amount"].replace("1234.50", "1,234.50 EUR")
        r["note"] = r["note"].replace("12345678" * 2 + "987", "1.23456781234568E+18").replace("&", "&amp;").replace("\n", " ")[:300]
        return None if r["name"] == "Null" else r
    out = check(lose)[1]
    assert "MISSING" in line(out, 6) and "zeros in front are gone" in line(out, 7) and "last digits" in line(out, 8)
    assert " ok " in line(out, 9) and "empty" in line(out, 10) and "HTML codes" in line(out, 15) and "cut at 300" in line(out, 17) and "line break is gone" in line(out, 3)


def test_dates():
    def swap(r):
        y, m, d = r["date"].split("-")
        return dict(safe(r), date=f"{y}-{d}-{m}" if int(d) < 13 else r["date"])
    assert "swapped" in line(check(swap)[1], 11)
    assert " ok " in line(check(lambda r: dict(safe(r), date=r["date"] + "T00:00:00Z"))[1], 11)
    assert "by country" in line(check(lambda r: dict(safe(r), date="/".join(reversed(r["date"].split("-")))))[1], 11)


def test_nothing_compared_is_never_ok():
    for raw in (b"", b"name,email\n", b"name\nPlain Control\n", b"PK\x03\x04zip"):
        code, out = check(raw=raw)
        assert code == 2 and "NOTHING COMPARED" in out
    assert hr.main(["check", "/no/such.csv"]) == 2


def test_other_encodings_and_semicolons():
    assert check(safe, encoding="utf-16")[0] == 0 and check(safe, delimiter=";")[0] == 0
    code, out = check(safe, encoding="cp1252")
    assert code == 1 and "not UTF-8" in out and "CHANGED" in line(out, 4)


def test_one_row_back_lists_the_others_as_missing():
    code, out = check(lambda r: r if r["name"] == "Plain Control" else None)
    assert code == 1 and "found: 1 of 18" in out and out.count("MISSING") == 18


def test_make_never_writes_over_a_file():
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t, "h.csv")
        assert hr.main(["make", str(p)]) == 0
        before = p.read_bytes()
        assert hr.main(["make", str(p)]) == 2 and p.read_bytes() == before


def test_worked_example_shows_what_the_script_prints():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert hr.main(["check", str(ROOT / "scripts/sample/back.csv")]) == 1
    assert buf.getvalue().rstrip() in (ROOT / "references/worked-example.md").read_text()
