---
nrhp_ref: '10000545'
nrhp_refs_all:
- '10000545'
name: Reed's Fort Post Office
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: .1 mi SW from the junction of Brassey and 6th Ave on Casino Creek Dr
gers_id: 8108a610-72e3-4c33-80e9-91dc6257dab1
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: -109.42405086899998
lat: 47.05814291200005
eave_height_m: 2.35
total_height_m: 3.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000545
quality:
  verdict: held-unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Held status with held_reason recorded; no judge verdict or rubric scores recorded, sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: 'MAJOR: matched footprint 130 m2 irregular (~15x10m, ML+OSM w835386629, 6.3m from
    point, road match Casino Creek Dr) vs nomination cabin 16.5x16.2 ft = 24.8 m2. Polygon is almost certainly
    a neighbouring house. Evidence form centred on centroid; footprint fit must not be trusted - needs
    rematch review.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/10000545.py
model_file: models/montana/fergus/models-by-gers/8108a610-72e3-4c33-80e9-91dc6257dab1.gltf
index: models/montana/fergus/index.yaml
---

# 10000545 — Reed's Fort Post Office

.1 mi SW from the junction of Brassey and 6th Ave on Casino Creek Dr, Lewistown, Fergus County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `8108a610-72e3-4c33-80e9-91dc6257dab1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000545.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

MAJOR: matched footprint 130 m2 irregular (~15x10m, ML+OSM w835386629, 6.3m from point, road match Casino Creek Dr) vs nomination cabin 16.5x16.2 ft = 24.8 m2. Polygon is almost certainly a neighbouring house. Evidence form centred on centroid; footprint fit must not be trusted - needs rematch review.

## Gaps

- Photos PDF not digitized ('has not yet been digitized'); substitute photos embedded in nomination Text PDF pp.31-40 viewed and cited
- Original shed addition on north (early-1900s photos) long gone - not modeled
- Door peep-hole / I-handle, notching detail not modeled; colour estimated (B/W)
- HELD (independent review): footprint mismatch above is disqualifying - model is evidence-form only, centred on a neighbouring polygon; do not publish as sited until rematched. Nomination also contradicts itself on orientation: S7 facade=south (door east/window west) vs photo captions facade=west, east=rear, south=blank side; S7 orientation retained, unresolved

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**10000545 Reed's Fort Post Office - manual review**

Sources actually read/viewed: Text S7; Photos PDF not digitized - substitute Text-PDF photos pp.31-36.
Nomination Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000545.pdf
Nomination Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000545.pdf
Script: pipeline/manual/10000545.py (bespoke; _batch2_builder footprint-rooted)
Renders: render1, render2 ()

### Render vs photo iteration
MAJOR footprint mismatch is the largest discrepancy: 130m2 polygon vs 24.8m2 cabin. Not modeled over - evidence cabin (16.5x16.2ft, low side-gable prism, south door east + 4/4 window west, log courses, purlins) centred on centroid, mismatch flagged in metadata for rematch. Render2 prism roof replaces hip-like fan.

Remaining gaps/mismatch: see bestModel.gaps and bestModel.footprintMismatch in
models/montana/by-gers/<gers>/metadata.json. Colours estimated where photos are
B/W and text is silent. No photo textures, no generic generator.

### Independent review (render3) — HELD

Footprint mismatch confirmed disqualifying: matched polygon 130m2 (~15x10m, OSM w835386629) vs nomination cabin 16.5x16.2ft=24.8m2; polygon is a neighbouring house, model is evidence-form only centred on its centroid and must not be published as sited until rematched. Form fixes only: ridge 3.55->3.15m low pitch, panel openings. Also flagged in metadata: nomination contradicts itself on orientation (S7 facade=south vs photo captions facade=west/east=rear/south=blank); S7 retained, unresolved. Render3 is form check only, NOT a pass.
Renders: render3 added; metadata iterations/renders/bytes updated by rerun.
