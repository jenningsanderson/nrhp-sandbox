---
nrhp_ref: '87001192'
nrhp_refs_all:
- '87001192'
name: Suntop Lookout
state: washington
county: Pierce
county_slug: pierce
city: Enumclaw
address: White River Ranger District on Suntop Mountain, 15 mi. NE of Mt. Rainier
gers_id: dba4c0eb-0fec-4ee7-8870-51fd0ae6f2f6
status: finished
publishable: true
held_reason: null
lon: -121.5965209
lat: 47.0410105
eave_height_m: 2.7
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001192
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Lookout shutters. Fix: Hip cab vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 87001192 — Suntop Lookout

White River Ranger District on Suntop Mountain, 15 mi. NE of Mt. Rainier, Enumclaw, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `dba4c0eb-0fec-4ee7-8870-51fd0ae6f2f6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.5965209, 47.0410105].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Suntop lookout cab pyramid hip roof wraparound windows shutters. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Lookout shutters
5. Fix loop + re-judge — Hip cab vs photo

## Gaps / inferred

- Cab detail simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Lookout shutters. Fix: Hip cab vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
