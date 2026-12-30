---
nrhp_ref: '80002409'
nrhp_refs_all:
- '80002409'
name: St. Paul's Episcopal Church
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 14th and Chouteau Sts.
gers_id: 2f4699e8-653c-470a-89c2-fcb4faed3e22
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: null
total_height_m: 1.746250000001016
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002409.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002409.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002409
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: 'SEVERE: Overture polygon 2m2 (2.0x1.8m, heightM 1.75) vs nomination 60x30ft, 40ft
    high. Polygon cannot root model; built to nomination dims centred on centroid. Match needs parent
    review/re-match.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002409.py
model_file: models/montana/chouteau/models-by-gers/2f4699e8-653c-470a-89c2-fcb4faed3e22.gltf
index: models/montana/chouteau/index.yaml
---

# 80002409 — St. Paul's Episcopal Church

14th and Chouteau Sts., Fort Benton, Chouteau County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `2f4699e8-653c-470a-89c2-fcb4faed3e22`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002409.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

SEVERE: Overture polygon 2m2 (2.0x1.8m, heightM 1.75) vs nomination 60x30ft, 40ft high. Polygon cannot root model; built to nomination dims centred on centroid. Match needs parent review/re-match.

## Gaps

- SEVERE footprint mismatch - see footprintMismatch; orientation north-front from photo captions, plan centred on footprint centroid only
- Rose window squared at this polygon count; leaded-glass detail not modelled
- Chimney positions reconciled from text+2 photos, approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80002409 St. Paul's Episcopal Church, Fort Benton — manual review**

Photo viewpoint compared: Front (north) & west / west & south 1979. Nomination Text+Photos PDFs read/viewed 2026-12-24 (cache conflation/batch2/cache/80002409-Text.pdf, 80002409-Photos.pdf).

Iterations: Render1: form correct vs photos (5 lancets/side, vestibule, rose, chimneys, crosses). Render2: unchanged geometry, final render.

Note: shared render() is a painter's-algorithm preview; diagonal wall triangles can cover openings in the PNG that are correctly placed in the glTF (depth-buffered viewers render them fine).

Remaining gaps: SEVERE footprint mismatch: 2m2 polygon vs 60x30ft/40ft church; built to nomination dims centred on centroid, north front from captions. Needs re-match.

### Independent review (render3) — HELD (severe footprint mismatch)
Re-read Section 7 (60x30ft, 40ft high, 5 lancets/side, 2 lancets + rose window rear/front end, vestibule, 4 chimneys, Celtic crosses, south shed room, 2ft curb), viewed both photos vs render2. Footprint verified: Overture polygon 2m2 (2.0x1.8m, heightM 1.75) — cannot be this church; model is built to nomination dims centred on centroid only. Geometry fixes applied (2 front lancets per text, rose trim ring, taller vestibule, slimmer chimneys, longer side lancets; openings quad fix) and render3 viewed vs photo1, but verdict is HELD: needs re-match to a real church footprint before any pass/rooted presentation.
