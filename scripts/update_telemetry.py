#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile

API = "https://api.github.com"
API_VERSION = "2022-11-28"
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "telemetry.svg"
CARD_LIMIT = 3

SELECTED_WORK = {
    "evalgate-slm": ("EvalGate-SLM", "LLM evaluation"),
    "resolveops-agent": ("ResolveOps Agent", "Agent workflows"),
    "finaudit-rag": ("FinAudit-RAG", "Document intelligence"),
    "issuelens-ai": ("IssueLens", "Applied ML"),
    "invoicematch-document-ai": ("InvoiceMatch", "Document AI"),
    "regulatory-compliance-hybrid-rag": ("IndicCompliance", "Hybrid retrieval"),
    "kubeiq-ops-agent": ("KubeIQ", "Cloud operations"),
    "saas-churn-early-warning-mlops": ("SaaS Churn", "ML monitoring"),
    "realtime-payment-fraud-redis": ("Payment Fraud", "ML inference"),
    "job-market-intelligence": ("Job Market Intel", "Data analytics"),
}


@dataclass(frozen=True)
class RepositoryActivity:
    title: str
    area: str
    pushed_at: datetime


def github_get(path: str, token: str | None) -> object:
    url = f"{API}{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": API_VERSION,
        "User-Agent": "RenoX23-profile-telemetry",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)

    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return json.load(response)
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt == 2:
                raise RuntimeError(
                    f"GitHub API request failed for {url}: {exc}"
                ) from exc
            time.sleep(2**attempt)
    raise AssertionError("GitHub request attempts exhausted")


def get_activity(username: str, token: str | None) -> list[RepositoryActivity]:
    username = urllib.parse.quote(username, safe="")
    entries = []
    page = 1
    while len(entries) < CARD_LIMIT:
        repos = github_get(
            f"/users/{username}/repos?type=owner&sort=pushed&direction=desc&per_page=100&page={page}",
            token,
        )
        if not isinstance(repos, list):
            raise TypeError("Expected a GitHub repository list")

        for repo in repos:
            if repo.get("private") or repo.get("fork") or repo.get("archived"):
                continue
            work = SELECTED_WORK.get(repo["name"].casefold())
            if work and repo.get("pushed_at"):
                pushed_at = datetime.fromisoformat(
                    repo["pushed_at"].replace("Z", "+00:00")
                )
                entries.append(RepositoryActivity(*work, pushed_at))
                if len(entries) == CARD_LIMIT:
                    return entries

        if len(repos) < 100:
            break
        page += 1

    if not entries:
        raise ValueError("No public project activity was found")
    return entries


def render_svg(entries: list[RepositoryActivity]) -> str:
    accents = ("#F5C475", "#B3C6FC", "#89D7BF")
    card_width = (912 - 12 * (len(entries) - 1)) // len(entries)
    cards = []
    descriptions = []

    for index, (entry, accent) in enumerate(zip(entries, accents, strict=False)):
        left = 24 + index * (card_width + 12)
        date = entry.pushed_at.strftime("%d %b %Y")
        descriptions.append(f"{entry.title}, pushed {date}")
        cards.append(
            f"""  <g transform="translate({left} 78)">
    <rect class="card" width="{card_width}" height="114" rx="10"/>
    <rect x="1" y="1" width="{card_width - 2}" height="112" rx="9" fill="{accent}" opacity=".065"/>
    <path d="M{card_width - 76} 114l62-86m-26 86l38-54" stroke="{accent}" stroke-width="7"
      opacity=".10" fill="none"/>
    <rect x="13" y="15" width="8" height="8" fill="{accent}" class="beat"
      style="animation-delay:{index * 0.7:.1f}s"/>
    <text class="tag" x="29" y="23">{escape(entry.area.upper())}</text>
    <text class="project" x="14" y="60">{escape(entry.title)}</text>
    <text class="date" x="14" y="91">{date}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="216" viewBox="0 0 960 216"
  role="img" aria-labelledby="title details">
  <title id="title">Recent project pushes</title>
  <desc id="details">{escape("; ".join(descriptions))}. Dates from GitHub public repositories.</desc>
  <style>
    .frame {{ fill:#101727; stroke:#515B77; }}
    .card {{ fill:#182239; stroke:#435171; }}
    .heading,.project {{ fill:#F5EBD9; font:700 27px "Segoe UI",Arial,sans-serif; }}
    .tag,.date,.source {{ fill:#BDC9EC; font:19px Consolas,monospace; }}
    .source {{ font-size:17px; }}
    .track {{ stroke:#59688C; }}
    .beam {{ stroke:#F5C475; stroke-width:2; stroke-dasharray:92 912; animation:scan 10s linear infinite; }}
    .beat {{ animation:beat 3.2s ease-in-out infinite; }}
    @keyframes scan {{ from {{ stroke-dashoffset:92; }} to {{ stroke-dashoffset:-912; }} }}
    @keyframes beat {{ 50% {{ opacity:.42; }} }}
    @media (prefers-color-scheme: light) {{
      .frame {{ fill:#F8F3E9; stroke:#C0A98B; }}
      .card {{ fill:#FFFFFF; stroke:#C0B4A1; }}
      .heading,.project {{ fill:#202B40; }}
      .tag,.date,.source {{ fill:#434D63; }}
      .track {{ stroke:#C2AD93; }}
      .beam {{ stroke:#985B10; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .beam {{ display:none; }}
      .beat {{ animation:none; }}
    }}
  </style>
  <rect class="frame" x=".5" y=".5" width="959" height="215" rx="14"/>
  <text class="heading" x="24" y="43">Recent project pushes</text>
  <text class="source" x="936" y="43" text-anchor="end">GITHUB ACTIVITY</text>
  <path class="track" d="M24 60H936"/>
  <path class="beam" d="M24 60H936"/>
{chr(10).join(cards)}
</svg>
"""


def main() -> int:
    username = os.getenv("GITHUB_USERNAME", "RenoX23")
    token = os.getenv("GITHUB_TOKEN")
    try:
        entries = get_activity(username, token)
        svg = render_svg(entries)
        if OUTPUT.exists() and OUTPUT.read_text(encoding="utf-8") == svg:
            print("Project activity unchanged.")
            return 0

        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=OUTPUT.parent, delete=False
        ) as temporary:
            staged = Path(temporary.name)
            try:
                temporary.write(svg)
                temporary.close()
                staged.replace(OUTPUT)
            finally:
                staged.unlink(missing_ok=True)
    except (OSError, TypeError, ValueError, RuntimeError) as exc:
        print(f"Telemetry generation failed: {exc}", file=sys.stderr)
        return 1

    print(f"Updated activity for {len(entries)} projects.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
