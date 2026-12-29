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
  review: pipeline/manual-review/10000545-REVIEW.md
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

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/10000545-REVIEW.md`._
