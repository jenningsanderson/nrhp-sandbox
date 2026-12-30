---
nrhp_ref: '100000888'
nrhp_refs_all:
- '100000888'
name: Gamble--Robinson Company Warehouse
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 302 E. Main St.
gers_id: e02f7ce3-c9cd-4476-8b64-fb3fec970b1e
status: finished
publishable: true
held_reason: null
lon: -109.42187988
lat: 47.068618099999995
eave_height_m: 5.0
total_height_m: 8.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000888.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000888.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000888
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: ML footprint 13.5x9.1m vs nominated 40x90ft (12.2x27.4m). Width roughly
    matches facade but depth is one-third of building; polygon appears truncated to south portion. Model
    is evidence form 12.2x27.4m anchored on footprint facade (SE) edge centre extending NW, so most of
    model lies outside the footprint polygon. Rear addition extends further NW.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100000888.py
model_file: models/montana/fergus/models-by-gers/e02f7ce3-c9cd-4476-8b64-fb3fec970b1e.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.42187988
  lat: 47.068618099999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000003c07e0b0fe5a5bc0649e4b27c8884740715985cd005b5bc02d7f19e7ca884740b7eba529025b5bc0933655f7c88847404df96b0d005b5bc03596b036c68847403c07e0b0fe5a5bc0649e4b27c8884740
  bbox:
  - -109.422007
  - 47.068549
  - -109.4217951
  - 47.0686921
  index_anchor_offset_m: 1.63
---

# 100000888 — Gamble--Robinson Company Warehouse

302 E. Main St., Lewistown, Fergus County, Montana.

Status **finished**. GERS `e02f7ce3-c9cd-4476-8b64-fb3fec970b1e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100000888.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- substantial, 40’ x 90’, brick and wood frame structure with a full basement
- flat roof is hidden behind a brick parapet
- 12’ x 20’ elevator penthouse sits atop the main roof just northeast of center
- dark brick wall surface is capped by a simple stepped parapet
- corbelled stringcourse marks the roofline
- west, or “rail-side,” façade is 90’ long and is dominated by loading docks

## Footprint mismatch

MAJOR: ML footprint 13.5x9.1m vs nominated 40x90ft (12.2x27.4m). Width roughly matches facade but depth is one-third of building; polygon appears truncated to south portion. Model is evidence form 12.2x27.4m anchored on footprint facade (SE) edge centre extending NW, so most of model lies outside the footprint polygon. Rear addition extends further NW.

## Gaps

- TEXT-ONLY: Photos PDF placeholder; no photos viewed
- MAJOR footprint mismatch (see footprintMismatch); identity of ML polygon as south portion assumed from facade-edge width/orientation, confidence medium in manifest
- No text height; parapet 6.2m/stepped 6.9m/penthouse roof 8.45m estimated from basement+main-story proportion; manifest area-default 5.0/6.99 rejected
- West window positions: text 'evenly-spaced' conflicts with 'center and north windows between dock segments' given dock dimensions; modelled to satisfy between-segments statement
- Painted east sign lettering omitted (blank panel); secondary-elevation variegated brick not distinguished (single wall material)
- Rear metal addition and enclosed dock segments are feed-mill-era alterations, modelled as described

## Judge / review summary

_No judge/review summary recorded in index.yaml._
