#!/bin/zsh
# Refait les captures des docs PDF depuis l'édition de développement : jeu inventé (mode démo), home isolé, fenêtres invisibles.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -n "${NO_BUILD:-}" ] || DEV=1 NO_INSTALL=1 ./build_app.sh >/dev/null
B="$PWD/mTALKIE dev.app/Contents/MacOS/mTALKIE"
mkdir -p docs/img
for l in fr en; do
  for s in ${=SHOTS:-vide liste filtre export voix lignes reglages apropos}; do
    H="$(mktemp -d)"
    CFFIXED_USER_HOME="$H" HOME="$H" "$B" -AppleLanguages "($l)" -demoShot $s -demoOut "$PWD/docs/img/$s-$l.png" >/dev/null 2>&1 || true
    rm -rf "$H"
    echo "docs/img/$s-$l.png"
  done
done
