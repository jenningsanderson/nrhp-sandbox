---
nrhp_ref: '87001188'
nrhp_refs_all:
- '87001188'
name: Winchester Mountain Lookout
state: washington
county: Whatcom
county_slug: whatcom
city: Sedro Wooley
address: Mt. Baker Wilderness Area overlooking the N fork of Nooksack River and W
  fork of Silesia Creek
gers_id: a7400d60-9744-461e-b568-dd19993cc5f9
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -121.6430571
lat: 48.9565348
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001188
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 4.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 87001188 — Winchester Mountain Lookout

Mt. Baker Wilderness Area overlooking the N fork of Nooksack River and W fork of Silesia Creek, Sedro Wooley, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `a7400d60-9744-461e-b568-dd19993cc5f9`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.6430571, 48.9565348].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Winchester Mountain lookout cabin catwalk sash/shutters.

Footprint 5.6x5.4m, area 29.8m2, rectangularity 0.99, u-axis 28.1deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Ornament/opening detail simplified vs nomination photo
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
