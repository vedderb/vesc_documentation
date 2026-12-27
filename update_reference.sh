#!/bin/bash
# Copies the parts of the LispBM reference that belong to LispBM into reference/lispbm: the language, the libraries, the images
# and the fonts, with their pictures. Takes a branch, tag or commit of LBM_REPO, master of vedderb/lispBM by default.
# README.md and express_*.md are about the extensions of the firmware. They are edited here and are not changed by this.
# Look at the difference before it is committed, as a correction that was only made here is lost.
set -e
cd "$(dirname "$0")"
R=reference/lispbm
repo=${LBM_REPO:-https://github.com/vedderb/lispBM.git}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

git init -q "$tmp"
git -C "$tmp" fetch -q --depth 1 "$repo" "${1:-master}"
git -C "$tmp" checkout -q FETCH_HEAD
for f in lbmref dynref displayref ttfref; do
    cp "$tmp/doc/$f.md" $R/
done

# Only the pictures that the pages show
shown=$(grep -ohE '(src="?|\]\()\.?/?images/[^ ">)]+' $R/*.md | sed 's|.*images/||' | sort -u)
for f in $R/images/*; do
    grep -qxF "$(basename "$f")" <<< "$shown" || rm "$f"
done
for f in $shown; do
    [ ! -f "$tmp/doc/images/$f" ] || cp "$tmp/doc/images/$f" $R/images/
    [ -f "$R/images/$f" ] || echo "missing: $R/images/$f"
done

echo "From $repo $(git -C "$tmp" log -1 --format='%h (%cs)')"
git status --short $R
