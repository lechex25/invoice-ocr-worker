# invoice-ocr-worker

Pulls scanned invoices (PDF) from a folder, asks an LLM to extract the fields we need
(supplier, tax id, date, totals, VAT lines) and writes one JSON file per invoice.

```bash
pip install -r requirements.txt
python -m worker.main --input ./inbox --output ./out
```
