#!/bin/bash
# Copies the parts of the LispBM reference that belong to LispBM into reference/lispbm: the language, the libraries, the images
# and the fonts, with their pictures. They come from the LispBM in vedderb/bldc on GitHub, as each version of the firmware has
# its own.
#
# update_reference.sh             from the release branch of this version, or from master when there is none yet
# update_reference.sh <branch>    from another branch or tag
#
# BLDC_REPO=<address or folder> takes another copy of bldc. README.md and express_*.md are about the extensions of the firmware.
# They are edited here and are not changed by this. Look at the difference before it is committed, as a correction that was only
# made here is lost.
set -eo pipefail
cd "$(dirname "$0")"
R=reference/lispbm
repo=${BLDC_REPO:-https://github.com/vedderb/bldc.git}
version=$(basename "$PWD")
branch=$1
if [ -z "$branch" ]; then
    branch=release_${version/./_}
    [ -n "$(git ls-remote --heads "$repo" "$branch")" ] || branch=master
fi

# Only the files that are needed are downloaded
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q --depth 1 --filter=blob:none --sparse --branch "$branch" "$repo" "$tmp"
git -C "$tmp" sparse-checkout set --no-cone /conf_general.h /lispBM/lispBM/doc/

fw=$(sed -nE 's/^#define\s+FW_VERSION_(MAJOR|MINOR)\s+([0-9]+).*/\2/p' "$tmp/conf_general.h" | paste -sd.)
if [ "$fw" != "$version" ]; then
    echo "$branch of bldc is firmware $fw, and this is the documentation of $version. Give the name of a branch of $version."
    exit 1
fi

doc=$tmp/lispBM/lispBM/doc
for f in lbmref dynref displayref ttfref; do
    cp "$doc/$f.md" $R/
done

# Only the pictures that the pages show
shown=$(grep -ohE '(src="?|\]\()\.?/?images/[^ ">)]+' $R/*.md | sed 's|.*images/||' | sort -u)
for f in $R/images/*; do
    grep -qxF "$(basename "$f")" <<< "$shown" || rm "$f"
done
for f in $shown; do
    [ ! -f "$doc/images/$f" ] || cp "$doc/images/$f" $R/images/
    [ -f "$R/images/$f" ] || echo "missing: $R/images/$f"
done

echo "From $branch of bldc, $(git -C "$tmp" log -1 --format='%h (%cs)'), firmware $fw"
git status --short $R
