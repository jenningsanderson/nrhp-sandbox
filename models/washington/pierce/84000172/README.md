---
nrhp_ref: '84000172'
nrhp_refs_all:
- '84000172'
name: Williams, Herbert, House
state: washington
county: Pierce
county_slug: pierce
city: Sumner
address: 1711 Elm St.
gers_id: d8467cac-41b0-4aa2-90db-0c5907c3acc4
status: finished
publishable: true
held_reason: null
lon: -122.2323726
lat: 47.2107537
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000172
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.6
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Distant photo. Fix: Inferred farmhouse.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 84000172 — Williams, Herbert, House

1711 Elm St., Sumner, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `d8467cac-41b0-4aa2-90db-0c5907c3acc4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.2323726, 47.2107537].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 cached; photo distant house in field. Farmhouse form inferred labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Distant photo
5. Fix loop + re-judge — Inferred farmhouse

## Gaps / inferred

- House distant in photo

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Distant photo. Fix: Inferred farmhouse.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.0} (mean 2.6). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
