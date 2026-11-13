import pytest

from worker.schema import InvalidInvoice, validate

GOOD = {
    "supplier_name": "Example Supplies SL",
    "supplier_tax_id": "B00000000",
    "invoice_number": "2025-0142",
    "issue_date": "2025-10-03",
    "net_total": 100.0,
    "vat_lines": [{"rate": 21, "amount": 21.0}],
    "gross_total": 121.0,
}


def test_good_invoice_passes():
    assert validate(dict(GOOD)) == GOOD


def test_missing_field():
    bad = dict(GOOD, supplier_tax_id="")
    with pytest.raises(InvalidInvoice, match="supplier_tax_id"):
        validate(bad)


def test_totals_must_add_up():
    with pytest.raises(InvalidInvoice):
        validate(dict(GOOD, gross_total=130.0))


def test_rounding_is_tolerated():
    validate(dict(GOOD, gross_total=121.04))


def test_bad_date():
    with pytest.raises(ValueError):
        validate(dict(GOOD, issue_date="03/10/2025"))
