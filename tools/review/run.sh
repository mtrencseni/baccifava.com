#!/bin/bash
# Three sequential Astra 6.3 review-and-fix rounds over the site text. Each round is committed separately.
cd "$(dirname "$0")/../.."
for N in 1 2 3; do
  if [ $N = 1 ]; then PREV="This is the first round."; else PREV="Earlier rounds' reports are in tools/review/round-*.md: read them first and look for what they missed; don't undo their fixes."; fi
  P="$(sed -e "s/{{N}}/$N/g" -e "s|{{PREV}}|$PREV|" tools/review/PROMPT.md)"
  timeout 50m codex exec -m gpt-6.3-astra -c model_reasoning_effort=high --sandbox workspace-write --skip-git-repo-check -C "$PWD" "$P" < /dev/null > tools/review/round-$N.log 2>&1
  echo "round $N exit $?" >> tools/review/done.log
  git add index.html tools/companies.py tools/names.py tools/review/round-$N.md >/dev/null 2>&1
  git commit -qm "Text review round $N (Astra 6.3): de-slop" >/dev/null 2>&1
done
echo "all done" >> tools/review/done.log
