---
nrhp_ref: '100011447'
nrhp_refs_all:
- '100011447'
name: Burkes-Belluschi House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 700 NW Rapidan Terrace
gers_id: b9a50f00-ad46-475e-9f42-c19e96bc0dc5
status: held
publishable: false
held_reason: Nomination not digitized (NPS returns PNG placeholder; substitute OPRD/Restore Oregon only)
  and latest Overture b9a50f00 unchanged cross/T 422m2 vs original 232m2 + later addition/teahouse; original
  vs addition lobe cannot be delineated confidently, footprint-fit 2/5 <2.5. Held pending digitized nomination/footprint
  split.
lon: -122.7093405
lat: 45.5282014
eave_height_m: 3.5
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011447
quality:
  verdict: held
  held_reason: Nomination not digitized (NPS returns PNG placeholder; substitute OPRD/Restore Oregon only)
    and latest Overture b9a50f00 unchanged cross/T 422m2 vs original 232m2 + later addition/teahouse;
    original vs addition lobe cannot be delineated confidently, footprint-fit 2/5 <2.5. Held pending digitized
    nomination/footprint split.
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: area 422 vs original ~232 m2
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100011447.py
model_file: models/oregon/multnomah/models-by-gers/b9a50f00-ad46-475e-9f42-c19e96bc0dc5.gltf
index: models/oregon/multnomah/index.yaml
---

# 100011447 — Burkes-Belluschi House

700 NW Rapidan Terrace, Portland, Multnomah County, Oregon.

Status **held** — held: Nomination not digitized (NPS returns PNG placeholder; substitute OPRD/Restore Oregon only) and latest Overture b9a50f00 unchanged cross/T 422m2 vs original 232m2 + later addition/teahouse; original vs addition lobe cannot be delineated confidently, footprint-fit 2/5 <2.5. Held pending digitized nomination/footprint split.. GERS `b9a50f00-ad46-475e-9f42-c19e96bc0dc5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011447.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

area 422 vs original ~232 m2

## Gaps

- HELD: 422m2 footprint far exceeds original house and merges later addition/teahouse; modelled main+addition massing only
- Render1->2 iteration in REVIEW.md

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100011447 Burkes-Belluschi House — REVIEW**

Status: **held**

Evidence: SUBSTITUTE OPRD Belluschi flat roof/ribbon/cedar; footprint 422m2 vs original 232m2.

Iteration (render1 -> render2, vs photos/text): Render1 addition massing overlaps; retained held render2.

Gaps: Held merged addition/teahouse.

Script: `pipeline/manual/100011447.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **held**.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/100011447-*.pdf; NOT DIGITIZED, substitute labelled).

Evidence: SUBSTITUTE (nomination not digitized, NPS returns PNG placeholder): Belluschi 1944-48 1st 2500sqft flat roof deep eaves ribbon windows east cedar/timber stone fireplace trellis entry
Decision: Match: Old b9a50f00 contains 700 NW Rapidan Ter, cross/T 422m2 vs original 232m2 + later addition/teahouse; substitute evidence cannot delineate original vs addition lobe confidently in latest polygon (unchanged)
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.0, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 2.0} mean 2.9. Footprint-fit >=2.5 required to publish.
Result: HELD GERS b9a50f00-ad46-475e-9f42-c19e96bc0dc5 models/oregon/multnomah/models-by-gers/b9a50f00-ad46-475e-9f42-c19e96bc0dc5.gltf bytes=45959 sha256=550d59862a8260c886b5d7b86f95901af01c63d0712f08a519083cc80d7b7990
Gaps: Nomination not digitized; substitute only
Held reason: Nomination not digitized (NPS returns PNG placeholder; substitute OPRD/Restore Oregon only) and latest Overture b9a50f00 unchanged cross/T 422m2 vs original 232m2 + later addition/teahouse; original vs addition lobe cannot be delineated confidently, footprint-fit 2/5 <2.5. Held pending digitized nomination/footprint split.
