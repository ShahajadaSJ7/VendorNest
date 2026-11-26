#!/usr/bin/env bash
# Recreate .agents/vendor at the pinned commits (needed for the applink symlinks).
set -euo pipefail
cd "$(dirname "$0")" && mkdir -p vendor && cd vendor
while read -r dir repo sha; do
  [ -d "$dir/.git" ] || git clone -q --filter=blob:none "https://github.com/$repo" "$dir"
  git -C "$dir" fetch -q --depth 1 origin "$sha" && git -C "$dir" checkout -q "$sha"
  echo "ok $dir @ ${sha:0:8}"
done <<'LIST'
anthropic-skills anthropics/skills e4bb5d960d87126ff3b3a8af1a104b7db67560ba
superpowers obra/superpowers 22f0b463e7a5e579904dd6211a520321035526f7
karpathy-skills multica-ai/andrej-karpathy-skills 2c606141936f1eeef17fa3043a72095b4765b9c2
agent-reach Panniantong/Agent-Reach c70ae6da5d39bc90e09ad2ae0575ccc89f31e284
agent-skills addyosmani/agent-skills 8c99fa36d90068c82d547f7c12a9d67a3e95f4ee
ponytail DietrichGebert/ponytail ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10
applink-as-a-skill hSenidMobileCPaaS/Applink-as-a-Skill 3f3a672f37669e862c89c65f386a3ee1475e9bce
LIST
# Optional research CLI (read-only web/GitHub/YouTube reading). Do NOT install the PyPI package named agent-reach.
# uv tool install ./agent-reach
