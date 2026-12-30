#!/usr/bin/env bash
# Preview this repo's deck locally, with live reload, using the slides-builder
# CLI from a checkout of github.com/jenningsanderson/slides.
#
#   ./scripts/slides_serve.sh            # serve at http://localhost:3000
#   ./scripts/slides_serve.sh outline    # print the slide order
#   ./scripts/slides_serve.sh lint       # check notes, alt text, asset paths
#   ./scripts/slides_serve.sh build      # write index.html once
#
# The builder is expected at ~/slides; point SLIDES_BUILDER at another checkout
# to override. Everything this script creates at the repo root (index.html and
# the vendor/, js/, css/ links) is git-ignored.
set -euo pipefail

BUILDER="${SLIDES_BUILDER:-$HOME/slides}"
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [ ! -f "$BUILDER/action.yml" ]; then
  echo "slides-builder not found at $BUILDER" >&2
  echo "  git clone https://github.com/jenningsanderson/slides \"$BUILDER\"" >&2
  echo "  (or set SLIDES_BUILDER to an existing checkout)" >&2
  exit 1
fi

CMD="${1:-serve}"
[ $# -gt 0 ] && shift

case "$CMD" in
  serve|build|watch|outline|lint) ;;
  *)
    echo "$CMD is not one of serve, build, watch, outline, lint." >&2
    echo "Run it against the builder directly:" >&2
    echo "  uv run --project \"$BUILDER\" slides $CMD ..." >&2
    exit 2
    ;;
esac

cd "$REPO"

# `slides serve` builds into the working folder and serves the deck from there,
# so Reveal.js, the terminal player and the CSS all have to be reachable at the
# repo root. In CI the GitHub Action copies these same three folders into dist/.
ln -sfn "$BUILDER/vendor" vendor
ln -sfn "$BUILDER/js" js
if [ -d slides/css ]; then ln -sfn slides/css css; else ln -sfn "$BUILDER/slides/css" css; fi

# The builder ignores the port in config.yaml, so set it here (--port overrides it).
[ "$CMD" = serve ] && set -- --port 3000 "$@"

exec uv run --project "$BUILDER" slides "$CMD" --slides-dir slides "$@"
