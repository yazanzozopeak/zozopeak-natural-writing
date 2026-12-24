"""Read-only lexical sanity check; never a judgement of authorship or meaning."""
import argparse
from collections import Counter
from pathlib import Path
import re
import sys

# Capture code first; URLs include query/fragment; normalize only common
# sentence-ending punctuation outside code, not URL encoding or case.
PATTERNS = [
    ("fenced_code", re.compile(r"(?ms)^\s*\x60{3,}[^\n]*\n.*?^\s*\x60{3,}[^\n]*$")),
    ("inline_code", re.compile(r"`[^`\n]+`")),
    ("url", re.compile(r"https?://[^\s<>\[\]\"']+")),
    ("email", re.compile(r"(?<![\w.])[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}(?!\w)")),
    ("number", re.compile(r"(?<![\w])(?:[+−-]?\d+(?:[.,:/،٫-]\d+)*(?:\s?[%٪])?)(?!\w)")),
]

def inventory(text):
    items = Counter()
    for kind, pattern in PATTERNS:
        def collect(match):
            token = match.group()
            if kind == "url":
                token = token.rstrip(".,;!?،؛؟")
                # Markdown and prose parentheses are often outside URLs.
                while token.endswith(")") and token.count(")") > token.count("("):
                    token = token[:-1]
            items[(kind, token)] += 1
            # Keep line boundaries so subsequent patterns don't span code.
            return re.sub(r"[^\n]", " ", match.group())
        text = pattern.sub(collect, text)
    return items

def compare(before, after):
    a, b = inventory(before), inventory(after)
    return a - b, b - a

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args(argv)
    try:
        missing, added = compare(args.before.read_text(encoding="utf-8-sig"),
                                 args.after.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError) as exc:
        print(f"Could not read UTF-8 inputs: {exc}", file=sys.stderr)
        return 2
    if not missing and not added:
        print("PASS: protected token multisets match. Review meaning separately.")
        return 0
    print("REVIEW: protected tokens differ. Inspect intentionally changed values.")
    # Printing only kinds/counts avoids echoing sensitive links or code by default.
    for label, changes in (("missing", missing), ("added", added)):
        counts = Counter()
        for (kind, _token), count in changes.items():
            counts[kind] += count
        print(label, dict(counts))
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
