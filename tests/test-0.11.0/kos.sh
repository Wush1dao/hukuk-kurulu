#!/bin/zsh
# Kullanım: kos.sh <koşu klasörü> <skill adı> [devam edilecek oturum]  — Test 1/2: sade, etkileşimsiz kurul koşusu
cd "$1" || exit 1
if [[ -n "$3" ]]; then
  ISTEM="Kullanım limiti nedeniyle bu oturum ve çalışan alt ajanlar yarıda kesildi; limit şimdi yenilendi. Hukuk Kurulu sürecine kaldığın yerden devam et. Geçici klasördeki dosyalara bakarak hangi adımların bittiğini belirle; biten adımları ve cevabını dosyasına yazmış ajanları tekrarlama, yalnızca cevabı eksik kalan ajanları aynı istemle (rol, model ve kurallar aynı) yeniden başlat. Skill'in bütün kurallarını uygulamaya devam et. Kesintiyi kayit.md'deki sapmalara yaz."
  RES=(--resume "$3")
else
  ISTEM="$(cat istem.md)"; RES=()
fi
claude -p "$ISTEM" "${RES[@]}" --model claude-opus-5-5 --effort high \
  --setting-sources project --strict-mcp-config --mcp-config "$HK_TEST/mcp.json" \
  --allowedTools Skill Agent TodoWrite Read Write Edit Glob Grep WebSearch WebFetch mcp__turk-hukuku-mevzuat mcp__turk-hukuku-ictihat \
  --disallowedTools Bash BashOutput KillShell NotebookEdit Monitor \
  --permission-mode acceptEdits --max-budget-usd 150 --output-format json > sonuc.json 2>> stderr.txt
echo "bitti $(date '+%H:%M')" >> stderr.txt
