#!/bin/bash
# Publish this folder to the live site, https://baccifava.com (/var/www/baccifava.com).
# The folder belongs to medea; mtrencseni has write access through an ACL, and new files
# inherit a default ACL that gives medea write access too. -rlt (not -a) so those ACLs apply.
set -euo pipefail
cd "$(dirname "$0")/.."
rsync -rlt --omit-dir-times --delete --exclude-from=.deployignore ./ /var/www/baccifava.com/
echo "deployed $(git rev-parse --short HEAD)$(git diff --quiet || echo ' + uncommitted changes') to https://baccifava.com"
