---
nrhp_ref: '91000179'
nrhp_refs_all:
- '91000179'
name: Indian Bar Trail Shelter
state: washington
county: Pierce
county_slug: pierce
city: Paradise
address: Mt. Rainier National Park
gers_id: a300a547-79e1-412c-844a-de82a89ebeaa
status: finished
publishable: true
held_reason: null
lon: -121.6397338
lat: 46.8259046
eave_height_m: 2.6
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000179
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.7
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized shelter. Fix: Inferred
    shelter.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 91000179 — Indian Bar Trail Shelter

Mt. Rainier National Park, Paradise, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `a300a547-79e1-412c-844a-de82a89ebeaa`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.6397338, 46.8259046].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached, photos not digitized; trail shelter open-front form inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Photos not digitized shelter
5. Fix loop + re-judge — Inferred shelter

## Gaps / inferred

- Photos not digitized; open front as porch

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized shelter. Fix: Inferred shelter.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.5} (mean 2.7). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
