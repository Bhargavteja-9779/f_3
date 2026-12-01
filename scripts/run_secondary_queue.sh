#!/usr/bin/env bash
# Sequential secondary analyses (resumable): usage run_secondary_queue.sh "calsize permec_dev ..."
cd "$(dirname "$0")/.."
for a in $1; do
  extra=""; case "$a" in sens_*|cv00_*) extra="--release --reason prereg-v1_secondary_frozen_code";; esac
  OMP_NUM_THREADS=${NT:-1} OPENBLAS_NUM_THREADS=${NT:-1} MKL_NUM_THREADS=${NT:-1} python3 scripts/run_secondary.py "$a" $extra >> "/tmp/claude-0/s_$a.log" 2>&1; rc=$?
  echo "$(date -u +%FT%H:%MZ) finished secondary $a (exit $rc)" >> /tmp/claude-0/queue.log
done
