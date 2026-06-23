#!/usr/bin/env bash
# Pushes this folder to a GitHub repo. Run it from inside this folder:
#   bash publish.sh https://github.com/YOUR-USERNAME/REPO-NAME.git
set -e

REMOTE="$1"
if [ -z "$REMOTE" ]; then
  echo "Usage: bash publish.sh <git-remote-url>"
  echo "Example: bash publish.sh https://github.com/MK-Ale/RISE-Practicum-Student-Onboarding.git"
  exit 1
fi

# raise upload buffer so the larger PDFs push cleanly over HTTPS
git config --global http.postBuffer 524288000

git init
git add -A
git commit -m "BU RISE Comp Neuro student setup guide"
git branch -M main
git remote add origin "$REMOTE" 2>/dev/null || git remote set-url origin "$REMOTE"
git push -u origin main

echo ""
echo "Pushed. Now on GitHub: Settings -> Pages -> Source: 'Deploy from a branch' -> main / (root) -> Save."
echo "Your site will be live in ~1 minute."
