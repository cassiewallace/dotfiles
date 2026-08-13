#!/usr/bin/env python3
"""Suggest missing spec questions from kickoff or planning notes.

This is intentionally lightweight. It does not decide requirements; it finds
signals in meeting notes that should trigger follow-up questions.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


CATEGORIES: dict[str, dict[str, list[str]]] = {
    "Entry Points": {
        "patterns": [r"\bentry\b", r"\bdeep link\b", r"\bpush\b", r"\bnotification\b", r"\bhome\b", r"\bprofile\b", r"\bonboarding\b"],
        "questions": [
            "Which exact entry points are in scope, and are any gated by role, eligibility, feature flag, platform, or app version?",
            "What should happen when a user re-enters the flow after completion, abandonment, or partial progress?",
        ],
    },
    "States": {
        "patterns": [r"\bempty\b", r"\bloading\b", r"\berror\b", r"\boffline\b", r"\btimeout\b", r"\bretry\b", r"\bfail"],
        "questions": [
            "Which loading, empty, error, offline, timeout, and retry states need explicit UI copy and behavior?",
            "Which states are recoverable by retry, refresh, support contact, or navigation away?",
        ],
    },
    "Interactions": {
        "patterns": [r"\btap\b", r"\bclick\b", r"\bsubmit\b", r"\bsave\b", r"\bedit\b", r"\bdelete\b", r"\bconfirm\b", r"\bcancel\b"],
        "questions": [
            "Which actions submit immediately, which require confirmation, and which must be idempotent?",
            "What validation happens before submission, and what data persists after failure or navigation?",
        ],
    },
    "Navigation": {
        "patterns": [r"\bback\b", r"\bclose\b", r"\bmodal\b", r"\bsheet\b", r"\btab\b", r"\bnavigate\b", r"\bscreen\b", r"\broute\b"],
        "questions": [
            "What should back, close, cancel, and system gestures do at each step?",
            "Does the flow push, present modally, replace the current flow, or return to an existing root?",
        ],
    },
    "Analytics": {
        "patterns": [r"\banalytic", r"\bmixpanel\b", r"\bevent\b", r"\btrack", r"\bproperty\b", r"\bmetric\b", r"\bconversion\b"],
        "questions": [
            "Which existing Notion analytics events/properties should be reused, and which new events need approval?",
            "For each event, what is the exact firing rule, platform coverage, and required property set?",
        ],
    },
    "Backend/API": {
        "patterns": [r"\bapi\b", r"\bbackend\b", r"\bserver\b", r"\bendpoint\b", r"\bopenapi\b", r"\bmodel\b", r"\bstate\b", r"\beligib"],
        "questions": [
            "Which backend endpoints, models, or state transitions prove or constrain the desired behavior?",
            "What authorization, eligibility, conflict, retry, and deduplication behavior should the backend enforce?",
        ],
    },
}

UNCERTAINTY_PATTERNS = [
    r"\btbd\b",
    r"\bnot sure\b",
    r"\bmaybe\b",
    r"\bfollow up\b",
    r"\bneed to decide\b",
    r"\bopen question\b",
    r"\bconfirm\b",
]


def read_text(path: str | None) -> str:
    if path:
        return Path(path).read_text(encoding="utf-8")
    return sys.stdin.read()


def matched_snippets(text: str, patterns: list[str], limit: int = 3) -> list[str]:
    snippets: list[str] = []
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text)
    for sentence in sentences:
        if len(snippets) >= limit:
            break
        if any(re.search(pattern, sentence, re.IGNORECASE) for pattern in patterns):
            cleaned = " ".join(sentence.strip().split())
            if cleaned:
                snippets.append(cleaned[:240])
    return snippets


def build_report(text: str) -> str:
    lowered = text.lower()
    hits: dict[str, list[str]] = {}
    for category, config in CATEGORIES.items():
        if any(re.search(pattern, lowered, re.IGNORECASE) for pattern in config["patterns"]):
            hits[category] = matched_snippets(text, config["patterns"])

    uncertainty = matched_snippets(text, UNCERTAINTY_PATTERNS, limit=8)

    if not hits and not uncertainty:
        return "No strong edge-case signals found. Ask the default question bank before drafting acceptance criteria.\n"

    lines = ["# Meeting Notes Prompt Refinement", ""]

    if uncertainty:
        lines.extend(["## Explicit Uncertainty Signals", ""])
        for snippet in uncertainty:
            lines.append(f"- {snippet}")
        lines.append("")

    lines.extend(["## Suggested Follow-Up Questions", ""])
    for category in CATEGORIES:
        if category not in hits:
            continue
        lines.append(f"### {category}")
        lines.append("")
        if hits[category]:
            lines.append("Signals:")
            for snippet in hits[category]:
                lines.append(f"- {snippet}")
            lines.append("")
        lines.append("Ask:")
        for question in CATEGORIES[category]["questions"]:
            lines.append(f"- {question}")
        lines.append("")

    missing = [category for category in CATEGORIES if category not in hits]
    if missing:
        lines.extend(["## Categories Not Evidenced In Notes", ""])
        for category in missing:
            lines.append(f"- {category}: still ask if the design or implementation surface implies it.")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Suggest follow-up questions from meeting notes.")
    parser.add_argument("path", nargs="?", help="Path to notes text. Reads stdin when omitted.")
    args = parser.parse_args()

    text = read_text(args.path)
    if not text.strip():
        print("No meeting notes provided.", file=sys.stderr)
        return 2

    print(build_report(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
