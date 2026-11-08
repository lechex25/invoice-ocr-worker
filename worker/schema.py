"""Fields we expect back from the model, and a light sanity check before writing them."""
from datetime import date

REQUIRED = ("supplier_name", "supplier_tax_id", "invoice_number", "issue_date", "net_total", "gross_total")


class InvalidInvoice(ValueError):
    pass


def validate(fields: dict) -> dict:
    missing = [k for k in REQUIRED if fields.get(k) in (None, "")]
    if missing:
        raise InvalidInvoice(f"missing fields: {', '.join(missing)}")
    date.fromisoformat(fields["issue_date"])
    vat = sum(float(line.get("amount", 0)) for line in fields.get("vat_lines") or [])
    if abs(float(fields["net_total"]) + vat - float(fields["gross_total"])) > 0.05:
        raise InvalidInvoice("net + VAT does not add up to gross")
    return fields
