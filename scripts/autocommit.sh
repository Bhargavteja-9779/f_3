#!/usr/bin/env bash
# Commit+push finished result units every 15 min while long queues run (C.4: commit each seed as it finishes).
cd "$(dirname "$0")/.."
while true; do
  sleep 900
  for i in 1 2 3; do
    if git add results/ 2>/dev/null && { git diff --cached --quiet || git commit -qm "[P9.3] autocommit finished result units | next: queue continues

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01D3tzdf6W5UXyxYTcVQA4xq"; }; then git push -q origin HEAD 2>/dev/null; break; fi
    sleep 20
  done
done
