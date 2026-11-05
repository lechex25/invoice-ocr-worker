import argparse
import json
import logging
import os
from pathlib import Path

from worker.extract import extract_invoice

log = logging.getLogger("worker")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract invoice fields from PDFs")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    logging.basicConfig(level=os.environ.get("LOG_LEVEL", "info").upper())

    args.output.mkdir(parents=True, exist_ok=True)
    for pdf in sorted(args.input.glob("*.pdf")):
        fields = extract_invoice(pdf)
        (args.output / f"{pdf.stem}.json").write_text(json.dumps(fields, indent=2))
        log.info("extracted %s", pdf.name)


if __name__ == "__main__":
    main()
