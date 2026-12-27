#!/bin/bash
# Copies the LispBM reference of the firmware into reference/lispbm, from the commits that are checked out in bldc and
# vesc_express next to this folder. Look at the difference before it is committed: a correction that was only made here is
# lost, and belongs in those repositories.
set -e
cd "$(dirname "$0")"
B=${BLDC:-../bldc} E=${EXPRESS:-../vesc_express} R=reference/lispbm

git -C "$B" show HEAD:lispBM/README.md > $R/README.md
for f in lbmref dynref displayref ttfref; do
    git -C "$B" show HEAD:lispBM/lispBM/doc/$f.md > $R/$f.md
done
for d in display wifi ble; do
    git -C "$E" show HEAD:main/$d/README.md > $R/express_$d.md
done

# Only the pictures that the text shows
rm -rf $R/images
mkdir $R/images
grep -ohE '(src="?|\]\()\.?/?images/[^ ">)]+' $R/*.md | sed 's|.*images/||' | sort -u | while read -r f; do
    git -C "$B" show "HEAD:lispBM/lispBM/doc/images/$f" > "$R/images/$f"
done

echo "From bldc $(git -C "$B" log -1 --format='%h (%cs)') and vesc_express $(git -C "$E" log -1 --format='%h (%cs)')"
git status --short $R
