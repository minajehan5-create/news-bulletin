#!/bin/sh
# Turn the repository's index.html into the public page.
#   site/build.sh INPUT.html OUTPUT.html
# The server runs this every hour. To test in a cloud session, from the repository root:
#   sh site/build.sh index.html /tmp/page.html
# A step that fails is skipped, so the page still comes out. With NEWS_STRICT=1 (the server's
# first try with new code) a failed step fails the build, and the last good code is used instead.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
IN=$1
OUT=$2
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export NEWS_STATE="${NEWS_STATE:-/tmp/news-build/state}"
export NEWS_IMG="${NEWS_IMG:-/tmp/news-build/img}"
export NEWS_FONTS="${NEWS_FONTS:-/usr/local/share/news-card/}"
mkdir -p "$NEWS_STATE" "$NEWS_IMG"
P="$WORK/page.html"
FAILED=0
grep -q '</html>' "$IN"
cp "$IN" "$P"

# run a command on a copy of the page and keep the copy only if it worked
step() {
    NAME=$1
    shift
    cp "$P" "$P.new"
    if "$@" "$P.new" && grep -q '</html>' "$P.new"; then
        mv "$P.new" "$P"
    else
        echo "step failed: $NAME" >&2
        FAILED=1
    fi
}

# images need Pillow and the fonts; a cloud session may have neither, and the page works without them
if [ -f "${NEWS_FONTS%/}/BalooBhaijaan2.ttf" ]; then
    step images timeout 900 nice -n 19 python3 "$HERE/images.py"
else
    echo "images skipped: no fonts here (the server has them)" >&2
fi
python3 "$HERE/weather.py" || true
step weather python3 "$HERE/weather.py" --inject
step kitchen python3 "$HERE/kitchen.py" --inject

# the page's own address, and the share row: the word "sharing", WhatsApp and the image button only
step share sed -i \
    -e 's|https%3A%2F%2Fmyreportanalytics.com%2Fnews%2F|https%3A%2F%2Fshakumaku.org%2F|g; s|https://myreportanalytics.com/news/|https://shakumaku.org/|g' \
    -e 's|<span>شاركه مع صديقك:</span>|<span>مشاركة</span>|g; s|<a class="tg"[^>]*>[^<]*</a>||g; s|href="https://wa.me/?text=|&%D8%B4%D9%83%D9%88%20%D9%85%D8%A7%D9%83%D9%88%D8%9F%20%7C%20|g'

# keep the visitor counter that is on the live page now; the server refreshes it every minute
if [ -n "${NEWS_LIVE:-}" ] && [ -f "$NEWS_LIVE" ]; then
    LIVE=$(grep -o '<span class="live"[^>]*>[^<|&]*</span>' "$NEWS_LIVE" | head -n 1 || true)
    if [ -n "$LIVE" ]; then
        step counter sed -i '0,/<span class="date">[^<]*<\/span>/s|<span class="date">[^<]*</span>|&'"$LIVE"'|'
    fi
fi
step verse python3 "$HERE/verse.py" --inject
# last: folds the stories under "read" and removes the source links
step read python3 "$HERE/read.py"
# hidden mark, just before the end of the body: this page was built from the repository
step mark sed -i 's|</body>|<!--built-from-repo-->&|'

if [ "$FAILED" = 1 ] && [ "${NEWS_STRICT:-0}" = 1 ]; then exit 1; fi
cp "$P" "$OUT"
echo "built: $(grep -o '<article' "$OUT" | wc -l) articles"
