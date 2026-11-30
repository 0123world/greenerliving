#!/usr/bin/env bash
# Downloads the images that the pages and stylesheets reference but that are not in
# assets/images/ yet from the live Mobirise site.
set -uo pipefail
cd "$(dirname "$0")/../.."

IMAGE_SOURCES=${IMAGE_SOURCES:-"https://r.mobirisesite.com/60246/assets/images https://greenliving.mobirisesite.com/assets/images"}

referenced=$(
  {
    grep -ohE 'assets/images/[^")]+' ./*.html
    grep -ohE '\.\./images/[^")]+' assets/css/mbr-additional.css | sed 's#^\.\./#assets/#'
  } | sort -u
)

missing=0
while IFS= read -r path; do
  [ -s "$path" ] && continue
  name=${path##*/}
  fetched=""
  # Mobirise also publishes slider images under a second name without hyphens.
  for candidate in "$name" "${name//-/}"; do
    for source in $IMAGE_SOURCES; do
      if curl --fail --silent --location --retry 2 --max-time 120 --output "$path.part" "$source/$candidate" \
        && file --brief --mime-type "$path.part" | grep -q '^image/'; then
        mv "$path.part" "$path"
        fetched=1
        echo "fetched  $path  <-  $source/$candidate"
        break 2
      fi
    done
  done
  rm -f "$path.part"
  if [ -z "$fetched" ]; then
    echo "MISSING  $path"
    missing=$((missing + 1))
  fi
done <<< "$referenced"

echo "$missing image(s) still missing"
[ "$missing" -eq 0 ]
