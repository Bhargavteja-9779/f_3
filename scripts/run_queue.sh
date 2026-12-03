#!/usr/bin/env bash
# Run experiments sequentially and commit/push after each (C.3/C.4). Usage: run_queue.sh "exp1 exp2 ..." 
cd "$(dirname "$0")/.."
for exp in $1; do
  extra=""; case "$exp" in release_*|posthoc_*) extra="--release --reason ${REASON:-prereg-v1_release_run_frozen_code}";; esac
  OMP_NUM_THREADS=${NT:-2} OPENBLAS_NUM_THREADS=${NT:-2} MKL_NUM_THREADS=${NT:-2} python3 run_all.py --mode full --experiment "$exp" $extra >> "/tmp/claude-0/q_$exp.log" 2>&1; rc=$?
  echo "$(date -u +%FT%H:%MZ) finished $exp (exit $rc)" >> /tmp/claude-0/queue.log
  git add results/ && git commit -qm "[P9.3] results: $exp

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Hw1gvEXL3jhkTnxAYNtRnH" && git push -q origin HEAD || echo "push failed $exp" >> /tmp/claude-0/queue.log
done
echo "QUEUE DONE" >> /tmp/claude-0/queue.log
