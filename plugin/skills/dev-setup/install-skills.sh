#!/bin/bash
# Install the kuei skills where Claude Code reads user-level skills.
# Use as a cloud environment's setup script, or run once on your own machine.
# Pinned to the release it ships with; it removes skills an earlier version left, then copies.
# A failed clone does not fail the script: a failing setup script would stop the session from starting.
rm -rf /tmp/kuei-src
git -c advice.detachedHead=false clone -q --depth 1 --branch v0.1.2 https://github.com/pitaya943/kuei.git /tmp/kuei-src \
  && mkdir -p "${HOME:-/root}/.claude/skills" \
  && rm -rf "${HOME:-/root}"/.claude/skills/{kuei,how,why,spec,shilaycow} "${HOME:-/root}"/.claude/skills/{dev,rs,kuei,sc,shilaycow}-* \
  && cp -r /tmp/kuei-src/plugin/skills/. "${HOME:-/root}/.claude/skills/" \
  || echo "kuei skills were not installed" >&2
