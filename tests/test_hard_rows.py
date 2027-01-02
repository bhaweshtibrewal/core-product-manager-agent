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
        assert hr.main(["sample"]) == 1
    assert buf.getvalue().rstrip() in (ROOT / "references/worked-example.md").read_text()


# Found by running the script on ordinary exports on 2027-01-02.
def test_amounts_with_a_decimal_comma_or_rs_in_front():
    for forms in (("10,00", "1.234,50", "0,00"), ("10,00 EUR", "1234,50 EUR", "0,00 EUR"), ("10,00", "1 234,50", "0,0"), ("Rs. 10.00", "Rs. 1,234.50", "Rs. 0.00")):
        said = dict(zip(("10.00", "1234.50", "0"), forms))
        out = check(lambda r: dict(safe(r), amount=said[r["amount"]]), delimiter=";")[1]
        assert " ok " in line(out, 9) and " ok " in line(out, 10), (forms, line(out, 9), line(out, 10))
    for wrong in ("123450", "12.345", "1.234", "1,234.5.0", "-1234,50", "1,234,50"):
        out = check(lambda r: dict(safe(r), amount=wrong if r["amount"] == "1234.50" else r["amount"]))[1]
        assert "CHANGED" in line(out, 9), wrong
    out = check(lambda r: dict(safe(r), amount="none" if r["amount"] == "0" else r["amount"]))[1]
    assert "no cell holds 0" in line(out, 10) and "empty" not in line(out, 10).split(":")[1]


def test_dates_with_a_short_time():
    for tail in (" 0:00", ", 12:00 AM", "T00:00:00Z"):
        out = check(lambda r: dict(safe(r), date=r["date"] + tail))[1]
        assert " ok " in line(out, 11) and " ok " in line(out, 12), (tail, line(out, 11))
        out = check(lambda r: dict(safe(r), date=".".join(reversed(r["date"].split("-"))) + tail))[1]
        assert "by country" in line(out, 11) and " note " in line(out, 12), (tail, line(out, 12))


def test_the_reason_is_the_right_one():
    gone = check(lambda r: dict(safe(r), note=""))[1]
    assert "cut at" not in line(gone, 17) and "no cell holds" in line(gone, 17)
    assert "cut at 300" in line(check(lambda r: dict(safe(r), note=r["note"][:300]))[1], 17)
    assert "cut at 303" in line(check(lambda r: dict(safe(r), note=r["note"][:300] + "..." * (len(r["note"]) > 300)))[1], 17)
    wrapped = check(lambda r: dict(safe(r), name="Mr " + r["name"], note="<p>" + r["note"] + "</p>"))[1]
    for n in (1, 3, 15, 17, 18):
        assert "other text around it" in line(wrapped, n), line(wrapped, n)
    assert "HTML codes" in line(check(lambda r: dict(safe(r), name=r["name"].replace("'", "&#39;")))[1], 18)
    excel = check(lambda r: dict(safe(r), note="1.23457E+18" if r["note"].isdigit() else r["note"]))[1]
    assert "last digits are gone" in line(excel, 8)


def test_a_title_above_the_header():
    text = f"Contacts\nname;email;amount\nPlain Control;{hr.address(1)};10.00\nTest Row;{hr.address(9)};1234.50\n"
    out = check(raw=text.encode())[1]
    assert " ok " in line(out, 1) and " ok " in line(out, 9)


def test_make_in_a_folder_that_is_not_there():
    with tempfile.TemporaryDirectory() as t:
        assert hr.main(["make", str(pathlib.Path(t, "no", "h.csv"))]) == 2
