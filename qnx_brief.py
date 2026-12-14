#!/usr/bin/env python3
"""qnx-brief: host tool for QNX 8.0 (QNX Everywhere) developers.

Analyzes QNX SDP build output (qcc/make logs) and produces a one-page
morning brief: what failed, what warned, and the single next action.
Runs on Windows/macOS/Linux; targets software built for QNX 8.0.
Stdlib only.
"""
import re, sys, json, collections

ERR = re.compile(r"(?P<file>[^\s:]+\.(?:c|cc|cpp|h|hpp|s|S)):(?P<line>\d+)(?::\d+)?:\s*(?P<kind>error|warning|note):\s*(?P<msg>.*)")
LINK = re.compile(r"(undefined reference to|ld: error|cannot find -l|collect2: error)(.*)")
TARGET = re.compile(r"(?:qcc|ntoaarch64-gcc|ntox86_64-gcc).*?-o\s+(\S+)")

def analyze(text):
    issues, targets = [], []
    for raw in text.splitlines():
        m = ERR.search(raw)
        if m:
            issues.append({**m.groupdict(), "line": int(m.group("line"))})
        elif LINK.search(raw):
            issues.append({"file": "(linker)", "line": 0, "kind": "error", "msg": raw.strip()[:200]})
        t = TARGET.search(raw)
        if t: targets.append(t.group(1))
    counts = collections.Counter(i["kind"] for i in issues)
    by_file = collections.Counter(i["file"] for i in issues if i["kind"] == "error")
    first_error = next((i for i in issues if i["kind"] == "error"), None)
    return {"errors": counts.get("error", 0), "warnings": counts.get("warning", 0),
            "targets_built": sorted(set(targets)),
            "hottest_files": by_file.most_common(5),
            "first_error": first_error,
            "status": "FAILED" if counts.get("error") else ("OK_WITH_WARNINGS" if counts.get("warning") else "CLEAN")}

def brief(a):
    lines = [f"# QNX build brief — {a['status']}",
             f"Errors: {a['errors']}  Warnings: {a['warnings']}  Targets: {', '.join(a['targets_built']) or 'none detected'}"]
    if a["hottest_files"]:
        lines.append("Hottest files: " + ", ".join(f"{f} ({n})" for f, n in a["hottest_files"]))
    if a["first_error"]:
        e = a["first_error"]
        lines.append(f"Next action: fix {e['file']}:{e['line']} — {e['msg']}")
    else:
        lines.append("Next action: deploy to QEMU/hardware and run the smoke test.")
    return "\n".join(lines)

if __name__ == "__main__":
    text = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()
    a = analyze(text)
    print(json.dumps(a, indent=2) if "--json" in sys.argv else brief(a))
    sys.exit(1 if a["errors"] else 0)
