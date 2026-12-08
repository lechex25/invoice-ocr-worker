# invoice-ocr-worker

Pulls scanned invoices (PDF) from a folder, asks an LLM to extract the fields we need
(supplier, tax id, date, totals, VAT lines) and writes one JSON file per invoice.
Invoices whose totals don't add up are listed in `out/failed.txt` instead.

The LLM is reached through an OpenAI-compatible proxy (LiteLLM), so the model can change
without touching the code.

## Run

```bash
pip install -r requirements.txt
export LITELLM_PROXY_API_BASE=...
export LITELLM_PROXY_API_KEY=...
python -m worker.main --input ./inbox --output ./out
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

Ask for your own proxy key; the shared dev key is no longer in the repo.
CI runs the regression set with the `ci` profile in `config/worker.yaml`.

## Docker

```bash
docker build -t invoice-ocr-worker .
docker run --rm -e LITELLM_PROXY_API_BASE -e LITELLM_PROXY_API_KEY \
    -v $PWD/inbox:/inbox -v $PWD/out:/out invoice-ocr-worker
```
