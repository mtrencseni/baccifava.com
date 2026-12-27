#!/bin/bash
# Publish this folder to the live site, https://baccifava.com (/var/www/baccifava.com).
# The folder belongs to medea; mtrencseni has write access through an ACL, and new files
# inherit a default ACL that gives medea write access too. -rlt (not -a) so those ACLs apply.
set -euo pipefail
cd "$(dirname "$0")/.."
rsync -rlt --omit-dir-times --delete --exclude-from=.deployignore ./ /var/www/baccifava.com/
# Cache-busting: stamp CSS/JS links in the live HTML with a content hash, so browsers fetch new versions.
V=$(cat style.css essay.js numbers.js map.js theme.js | sha1sum | cut -c1-10)
for f in /var/www/baccifava.com/index.html /var/www/baccifava.com/hu/index.html; do
  [ -f "$f" ] && sed -i -E "s#(href|src)=\"((\.\./)?(style\.css|essay\.js|numbers\.js|map\.js|theme\.js))\"#\1=\"\2?v=$V\"#g" "$f"
done
echo "deployed $(git rev-parse --short HEAD)$(git diff --quiet || echo ' + uncommitted changes') to https://baccifava.com"
