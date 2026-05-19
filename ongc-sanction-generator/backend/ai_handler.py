"""
AI Handler - Generates ONGC sanction notes using xAI Grok API
"""

import json
import os
import urllib.request
import urllib.error

GROK_API_URL = "https://api.x.ai/v1/chat/completions"
MODEL = "grok-3"


def _call_grok(prompt: str) -> str:
    api_key = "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"  # <-- Enter your API key here manually
    if not api_key:
        raise ValueError("GROK_API_KEY environment variable is not set.")

    payload = {
        "model": MODEL,
        "max_tokens": 4096,
        "messages": [{"role": "user", "content": prompt}],
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        GROK_API_URL,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            return body["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8")
        raise RuntimeError(f"Grok API error {e.code}: {err_body}")


def _build_prompt(d: dict) -> str:
    items_text = ""
    for i, item in enumerate(d.get("items", []), 1):
        if item.get("description"):
            items_text += f"  {i}. {item.get('description')} | MATCODE: {item.get('matcode','N/A')} | Unit: {item.get('unit','')} | Rate: {item.get('rate','')} | Qty: {item.get('qty','')} | Total: {item.get('total','')}\n"

    quotations_text = ""
    for q in d.get("quotations", []):
        if q.get("vendor"):
            quotations_text += f"  - {q.get('vendor')} | Basic: {q.get('basic','')} | GST: {q.get('gst','')} | Total: {q.get('total_quote','')} | Rank: {q.get('rank','')}\n"

    return f"""You are an expert ONGC officer. Write a complete formal ONGC-style sanction note for Cauvery Asset, Karaikal.

INPUT:
Department: {d.get('department','Infocom Services')}
Location: {d.get('location','Cauvery Asset, Karaikal')}
Subject: {d.get('subject','')}
Item Type: {d.get('item_type','')}
Item Description: {d.get('item_description','')}
Deployment Location: {d.get('deployment_location','')}
Justification: {d.get('justification','')}
Equipment Status: {d.get('equipment_status','')}
Warranty: {d.get('warranty_years','3')} years
PR Number: {d.get('pr_number','xx')}
PR Status: {d.get('pr_status','Released')}
Release Strategy: {d.get('release_strategy','MRP, C2, L2')}
Procurement Mode: {d.get('procurement_mode','GeM')}
BDP Clause: {d.get('bdp_clause','BDP 7.6')}
Sanctioning Authority: {d.get('sanctioning_authority','L-II')}
Approval Type: {d.get('approval_type','A/A and E/S')}
Total Cost: {d.get('total_cost','xx')}
Additional Notes: {d.get('additional_notes','')}
Items:
{items_text}
Quotations:
{quotations_text}

Write sections: **Sub:**, **Introduction:**, **Current Infrastructure:**, **Objective:**, **Project:**, **Warranty & AMC:**, **Financial Implication:**, **Proposal:**
Use formal PSU/GoI language. Bold section headers. Output ONLY the note text."""


def generate_sanction_note(form_data: dict) -> str:
    prompt = _build_prompt(form_data)
    return _call_grok(prompt)