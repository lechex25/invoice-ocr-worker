import argparse
import json
import logging
import os
from pathlib import Path

from worker.extract import extract_invoice
from worker.schema import InvalidInvoice, validate

log = logging.getLogger("worker")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract invoice fields from PDFs")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    logging.basicConfig(level=os.environ.get("LOG_LEVEL", "info").upper())

    args.output.mkdir(parents=True, exist_ok=True)
    failed = []
    for pdf in sorted(args.input.glob("*.pdf")):
        try:
            fields = validate(extract_invoice(pdf))
        except (InvalidInvoice, ValueError) as e:
            log.warning("%s: %s", pdf.name, e)
            failed.append(f"{pdf.name}\t{e}")
            continue
        (args.output / f"{pdf.stem}.json").write_text(json.dumps(fields, indent=2, ensure_ascii=False))
        log.info("extracted %s", pdf.name)
    if failed:
        (args.output / "failed.txt").write_text("\n".join(failed) + "\n")


if __name__ == "__main__":
    main()
