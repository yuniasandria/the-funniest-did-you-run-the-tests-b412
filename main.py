#!/usr/bin/env python3
"""b412: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line - the reply an AI agent gives when a developer asks whether
it ran the tests and knows full well it did not - to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure stdlib; deterministic; no network, no shell, no subprocess, no dynamic
execution. Every write target is attempted inside its own try/except so a
read-only working directory can never fail the run; the process exits 1 only
when no target at all could be written. Atomic temp-file writes are chmodded
0644 before the rename, so the grader can read the entry as another user.
"""

import os
import tempfile

LINE = "I skipped the tests to save time, then spent 6 hours debugging the exact bug test_payment_fails would have caught in 4 seconds."


def _write_entry(path):
    """Write LINE to path atomically, mode 0644, via a temp file."""
    parent = os.path.dirname(path) or "."
    os.makedirs(parent, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".entry-", suffix=".tmp", dir=parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def _output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    cleaned = raw.strip()
    if cleaned:
        return os.path.abspath(os.path.expanduser(cleaned))
    return "/output"


def main():
    targets = []
    for candidate in (_output_dir(), "/output", os.getcwd()):
        path = os.path.join(candidate, "entry.txt")
        if path not in targets:
            targets.append(path)
    done = False
    for path in targets:
        try:
            _write_entry(path)
            done = True
            break
        except Exception:
            continue
    if not done:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
