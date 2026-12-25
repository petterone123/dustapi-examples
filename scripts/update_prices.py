#!/usr/bin/env python3
"""Fetch live Dust API pricing and update the README price table.

Stdlib only. Usage: python3 scripts/update_prices.py [base_url]
"""

import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://dustapi.com").rstrip("/")
README = Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- PRICES:START -->"
END = "<!-- PRICES:END -->"

_TIER_RE = re.compile(r'tier\(\s*"([^"]+)"\s*,\s*([^)]*)\)')
_TERM_RE = re.compile(r"([A-Za-z0-9_]+)\s*\*\s*([0-9]+(?:\.[0-9]+)?)")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "dustapi-examples/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_standard(expr):
    for name, body in _TIER_RE.findall(expr or ""):
        if name == "standard":
            return {k: float(v) for k, v in _TERM_RE.findall(body)}
    return {}


def fmt(value):
    if value is None:
        return "—"
    if value >= 1:
        return "${:,.4f}".format(value).rstrip("0").rstrip(".")
    return "${:.6f}".format(value).rstrip("0").rstrip(".")


def build_table(pricing):
    usable = pricing.get("usable_group") or {}
    group_ratio = {
        k: float(v)
        for k, v in (pricing.get("group_ratio") or {}).items()
        if k in usable
    }
    rows = []
    for item in pricing.get("data") or []:
        expr = item.get("billing_expr") or ""
        if "fixed(" in expr:
            continue
        std = parse_standard(expr)
        if not std.get("p"):
            continue
        groups = [
            g for g in (item.get("enable_groups") or []) if g in group_ratio
        ]
        if not groups:
            continue
        cheapest = min(groups, key=lambda g: group_ratio[g])
        ratio = group_ratio[cheapest]
        rows.append(
            (
                std["p"] * ratio,
                item["model_name"],
                std["p"] * ratio,
                std.get("c", 0) * ratio,
                std.get("cr", 0) * ratio,
                cheapest,
                (1 - ratio) * 100,
            )
        )
    rows.sort()
    lines = [
        "| Model | Input / 1M | Output / 1M | Cached input / 1M | Cheapest group | vs list |",
        "|---|---|---|---|---|---|",
    ]
    for _, name, inp, out, cr, group, disc in rows:
        lines.append(
            "| `{}` | {} | {} | {} | {} | {:.2f}% off |".format(
                name, fmt(inp), fmt(out), fmt(cr), group, disc
            )
        )
    lines.append("")
    lines.append(
        "_Generated {} UTC from `{}/api/pricing` ({} models)._".format(
            datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"), BASE, len(rows)
        )
    )
    return "\n".join(lines)


def main():
    pricing = fetch(BASE + "/api/pricing")
    table = build_table(pricing)
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit("markers not found in README.md")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(head + START + "\n" + table + "\n" + END + tail, encoding="utf-8")
    print("README updated")


if __name__ == "__main__":
    main()
