---
nrhp_ref: '80003351'
nrhp_refs_all:
- '80003351'
name: Gill, J. K., Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 356 State St.
gers_id: 07899b04-5271-4f15-83d7-1b2187bbacf7
status: held
publishable: false
held_reason: Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining
  Adolph Block/rear mass, needs rematch/split
lon: -123.0397451
lat: 44.9398764
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003351
quality:
  verdict: held
  held_reason: Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining
    Adolph Block/rear mass, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-adjacent
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/80003351.py
model_file: models/oregon/marion/models-by-gers/07899b04-5271-4f15-83d7-1b2187bbacf7.gltf
index: models/oregon/marion/index.yaml
---

# 80003351 — Gill, J. K., Building

356 State St., Salem, Marion County, Oregon.

Status **held** — held: Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining Adolph Block/rear mass, needs rematch/split. GERS `07899b04-5271-4f15-83d7-1b2187bbacf7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003351.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-adjacent

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003351 — Gill, J. K., Building (Salem)**

Verdict: HELD — do not publish as sited (pending separate reviewer)
Held reason: Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining Adolph Block/rear mass, needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Italianate 1868, 2st brick 24x80ft, north facade 3 bays tripartite arcade cast-iron columns ground shops, elongated 2nd sash hooded corbelled lintels, belt course brick panels corbelled parapet crest (removed, bracket cornice added), painted face brick, rear addition. Photos north arcade/3 windows, historic books sign

Model: bespoke `pipeline/manual/80003351.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 333 m2, GERS `07899b04-5271-4f15-83d7-1b2187bbacf7`).
Eave 7.6 m, total 8.2 m, roof `flat_roof`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof form/centering, feature placement, chimney/dormer seating, band/porch proportions checked against photos and adjusted.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/80003351.py`; packet `models/oregon/by-gers/07899b04-5271-4f15-83d7-1b2187bbacf7/model.gltf` +
`metadata.json` (221463 bytes, sha256 fb38d0cc5a1c05cb…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/80003351.py`: tripartite ground-story arcade and central parapet crest were absent; added three arched shopfronts and crest. Still held for rematch/split. Regenerated; render3 viewed (render3). Verdict: HELD — Footprint 333m2/8x41.6m vs 24x80ft (178m2) building+rear addition; length merges adjoining Adolph Block/rear mass, needs rematch/split.
