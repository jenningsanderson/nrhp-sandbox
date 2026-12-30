---
nrhp_ref: '84003532'
nrhp_refs_all:
- '84003532'
name: Simpson Logging Company Locomotive No. 7 and Peninsular Railway Caboose No. 700
state: washington
county: Mason
county_slug: mason
city: Shelton
address: 3rd and Railroad Aves.
gers_id: 2ecae1ab-20df-4874-8e3d-9468f6c8a3bb
status: finished
publishable: true
held_reason: null
lon: -123.1022519
lat: 47.2127552
eave_height_m: 0.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003532.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003532.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003532
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.7
  scores:
    massing: 3.0
    openings: 2.5
    features: 3.5
    materials: 3.0
    footprint: 1.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: Object on parcel footprint.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Object vs parcel footprint. Fix: Locomotive+caboose
    silhouette kept centred.'
sculpt: sculpt.py
index: models/washington/mason/index.yaml
---

# 84003532 — Simpson Logging Company Locomotive No. 7 and Peninsular Railway Caboose No. 700

3rd and Railroad Aves., Shelton, Mason County, Washington.

Status **finished** (ship everything, quality noted). GERS `2ecae1ab-20df-4874-8e3d-9468f6c8a3bb`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-123.1022519, 47.2127552].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Object locomotive+caboose, photo viewed beside street. Simplified boiler/cab/stack/dome/drivers + caboose/cupola centred on anchor; footprint is adjacent parcel.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Object vs parcel footprint
5. Fix loop + re-judge — Locomotive+caboose silhouette kept centred

## Gaps / inferred

- Footprint does not describe object; fit low
- Boiler boxed, lettering omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Object vs parcel footprint. Fix: Locomotive+caboose silhouette kept centred.
Final scores: {'massing': 3.0, 'openings': 2.5, 'features': 3.5, 'materials': 3.0, 'footprint': 1.5} (mean 2.7). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
