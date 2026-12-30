---
nrhp_ref: '83004254'
nrhp_refs_all:
- '83004254'
name: FIREBOAT NO.1
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: Marine Park on Ruxton Way
gers_id: 5d959a44-df55-49a7-816f-1695192331e1
status: finished
publishable: true
held_reason: null
lon: -122.4806011
lat: 47.2822889
eave_height_m: 2.6
total_height_m: 2.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004254
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.5
  scores:
    massing: 2.5
    openings: 2.5
    features: 3.0
    materials: 2.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Vessel object. Fix: Hull/cabin/mast.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 83004254 — FIREBOAT NO.1

Marine Park on Ruxton Way, Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `5d959a44-df55-49a7-816f-1695192331e1`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4806011, 47.2822889].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: fireboat vessel hull cabin mast monitors. Object not building.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Vessel object
5. Fix loop + re-judge — Hull/cabin/mast

## Gaps / inferred

- Vessel simplified; footprint water/site fill 0.31

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Vessel object. Fix: Hull/cabin/mast.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 3.0, 'materials': 2.5, 'footprint': 2.0} (mean 2.5). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
