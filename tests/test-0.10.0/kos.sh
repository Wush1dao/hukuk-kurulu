#!/bin/zsh
# Kullanım: kos.sh <ham-klasörü> <tavan $>  — worker'a benzer sade, etkileşimsiz bir kurul koşusu
cd "$1" || exit 1
claude -p "$(cat istem.md)" --model claude-opus-5-5 --effort high \
  --setting-sources project --strict-mcp-config --mcp-config ../mcp.json \
  --allowedTools Skill Agent TodoWrite Read Write Edit Glob Grep WebSearch WebFetch mcp__turk-hukuku-mevzuat mcp__turk-hukuku-ictihat \
  --disallowedTools Bash BashOutput KillShell NotebookEdit Monitor \
  --permission-mode acceptEdits --max-budget-usd "$2" --output-format json > sonuc.json 2> stderr.txt
echo "bitti $(date '+%H:%M')" >> stderr.txt
