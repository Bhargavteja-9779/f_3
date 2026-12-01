#!/usr/bin/env bash
# Wait for a PID to exit, then run a command (used to serialise memory-heavy jobs; cgroup limit ~14 GB).
pid=$1; shift
while kill -0 "$pid" 2>/dev/null; do sleep 30; done
exec "$@"
