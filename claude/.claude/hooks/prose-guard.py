#!/usr/bin/env python3
"""Stop hook: block banned phrasing in the assistant's final prose.

Reads the Stop hook payload on stdin, pulls the assistant text emitted since the
last real user turn, and blocks the turn if banned phrasing survived.

Code fences, inline code spans, and blockquote lines are stripped first, so
quoting someone else's em dash or phrasing is not a violation. Only my own prose
is checked.
"""

import json
import re
import sys

BANNED = [
    # Explicitly prohibited by name. "load-bear" as a stem also catches the
    # mid-token save ("load-bear— is doing actual work"), which is the failure
    # mode that got the phrase banned in the first place.
    (r"load-bear", "load-bearing"),
    (r"doing (real|actual|a lot of) work", "doing real/actual work"),
    # "worth" + a speech-act verb, enumerated rather than \w+ing because the tic is
    # specifically announcing that something will be said. "worth doing", "worth
    # trying", "not worth optimizing" judge an action and are legitimate.
    (r"\bworth (stat|say|not|know|flag|mention|call|nam|highlight|repeat|emphasi[sz]|"
     r"stress|underscor|spell|point|clarif|add|remember|recall|observ|remark|quantif|"
     r"restat|reiterat|unpack|be explicit|being explicit)\w*",
     "worth <speech act>"),
    (r"\b(put|putting|stated?) (plainly|bluntly)\b|\bto put it (plainly|bluntly|simply)\b",
     "put plainly"),
    (r"—", "em dash"),
    # Announcing instead of saying.
    (r"\bto be clear\b", "to be clear"),
    (r"\blet me be (clear|direct)\b", "let me be clear/direct"),
    (r"\bhere's the thing\b", "here's the thing"),
    (r"\bthe real (fix|issue|problem|answer) is\b", "the real X is"),
    (r"\bthe operative word\b", "the operative word"),
    (r"\bis the point\b", "is the point"),
    (r"\bcrucially\b", "crucially"),
    (r"\bat the end of the day\b", "at the end of the day"),
    (r"\bhonestly\b|\bto be honest\b", "honest hedging"),
    # Disguises for the significance-announcer frame. Banning only the "worth X"
    # tokens above just moves the tic: the same clause comes back as "two things
    # that came up" or "one thing to know". The frame is the violation, so the
    # rewrites get caught too. Each pattern needs a following noun or verb so
    # ordinary uses ("keep the change in its layer") do not match.
    (r"\bworth (your|the) (call|while|time|attention)\b", "worth your call"),
    (r"\b(one|another|some) thing to (know|note|flag|mention)\b", "one thing to know"),
    (r"\bsomething to (know|note|flag|keep in mind|be aware of)\b", "something to know"),
    (r"\b(keep|bear) in mind\b", "keep in mind"),
    (r"\bfor what it'?s worth\b", "for what it's worth"),
    (r"\bof note\b|\bnotably\b", "of note/notably"),
    (r"\b(a few|several|two|three|four|\d+) things?\b[^.\n]{0,40}?"
     r"\b(came up|to know|to flag|to note|i did not|i didn'?t|you should)\b",
     "counted-items preamble"),
]


def strip_quoted(text: str) -> str:
    """Remove content that is not my own prose."""
    text = re.sub(r"```.*?```", " ", text, flags=re.S)  # fenced blocks
    text = re.sub(r"~~~.*?~~~", " ", text, flags=re.S)
    # Inline code. The delimiter is a run of n backticks closed by the same run, so a span
    # written as ``a `b` c`` strips whole instead of pairing the wrong delimiters. Newlines are
    # allowed because a backticked phrase can wrap across lines. Over-stripping risks missing a
    # violation; under-stripping blocks a turn wrongly, which is worse.
    text = re.sub(r"(`+)(?:(?!\1).)*\1", " ", text, flags=re.S)
    text = "\n".join(
        line for line in text.splitlines() if not line.lstrip().startswith(">")
    )
    return text


def final_assistant_prose(transcript_path: str) -> str:
    rows = []
    try:
        with open(transcript_path) as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    except OSError:
        return ""

    blocks = []
    for row in reversed(rows):
        row_type = row.get("type")
        if row_type == "user":
            content = row.get("message", {}).get("content")
            is_tool_result = isinstance(content, list) and any(
                isinstance(c, dict) and c.get("type") == "tool_result" for c in content
            )
            if not is_tool_result:
                break
        if row_type == "assistant":
            for chunk in row.get("message", {}).get("content", []) or []:
                if (
                    isinstance(chunk, dict)
                    and chunk.get("type") == "text"
                    and chunk.get("text", "").strip()
                ):
                    blocks.append(chunk["text"])
    blocks.reverse()
    return "\n\n".join(blocks)


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    # Never re-block a turn that is already a retry of this hook's feedback.
    if payload.get("stop_hook_active"):
        sys.exit(0)

    transcript = payload.get("transcript_path")
    if not transcript:
        sys.exit(0)

    prose = strip_quoted(final_assistant_prose(transcript))
    if not prose.strip():
        sys.exit(0)

    hits = []
    for pattern, label in BANNED:
        match = re.search(pattern, prose, flags=re.I)
        if match:
            hits.append(f'"{match.group(0)}" ({label})')

    if not hits:
        sys.exit(0)

    reason = (
        "Banned phrasing in your response: "
        + "; ".join(hits)
        + ". These are prohibited outright (see the no-ai-cliche-phrasing memory). "
        "Do not swap the word for a synonym: the sentence frame that wanted it is "
        "the error. Delete the clause and state the causal fact or the content "
        "directly, then reply again."
    )
    print(json.dumps({"decision": "block", "reason": reason}))
    sys.exit(0)


if __name__ == "__main__":
    main()
