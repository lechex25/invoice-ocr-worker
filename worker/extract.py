import json
import os
from pathlib import Path

from openai import OpenAI, RateLimitError
from pypdf import PdfReader
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

PROMPT = (
    "Extract supplier_name, supplier_tax_id, invoice_number, issue_date (ISO), net_total, "
    "vat_lines (each with rate and amount) and gross_total from this invoice. Answer with JSON only.\n\n{text}"
)


def _client() -> OpenAI:
    return OpenAI(base_url=os.environ["LITELLM_PROXY_API_BASE"], api_key=os.environ["LITELLM_PROXY_API_KEY"])


@retry(retry=retry_if_exception_type(RateLimitError), wait=wait_exponential(min=2, max=30),
       stop=stop_after_attempt(5))
def _complete(text: str) -> str:
    resp = _client().chat.completions.create(
        model=os.environ.get("LLM_MODEL", "invoice-extract"),
        messages=[{"role": "user", "content": PROMPT.format(text=text)}],
        temperature=0,
    )
    return resp.choices[0].message.content


def extract_invoice(pdf: Path) -> dict:
    text = "\n".join(page.extract_text() or "" for page in PdfReader(pdf).pages[:12])
    return json.loads(_complete(text))
