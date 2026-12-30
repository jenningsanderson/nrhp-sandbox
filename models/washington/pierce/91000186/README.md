---
nrhp_ref: '91000186'
nrhp_refs_all:
- '91000186'
name: Sunset Park Patrol Cabin
state: washington
county: Pierce
county_slug: pierce
city: Mowich Lake Entrance
address: Mt. Rainier National Park
gers_id: dbc768be-8d9b-4fe9-9f8c-2bb5c4d68588
status: finished
publishable: true
held_reason: null
lon: -121.8994515
lat: 46.8828663
eave_height_m: 2.8
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000186
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.8
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 4.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized cabin. Fix: Inferred.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 91000186 — Sunset Park Patrol Cabin

Mt. Rainier National Park, Mowich Lake Entrance, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `dbc768be-8d9b-4fe9-9f8c-2bb5c4d68588`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.8994515, 46.8828663].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached, photos not digitized; NPS patrol cabin inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Photos not digitized cabin
5. Fix loop + re-judge — Inferred

## Gaps / inferred

- Photos not digitized

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Photos not digitized cabin. Fix: Inferred.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 4.0} (mean 2.8). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
