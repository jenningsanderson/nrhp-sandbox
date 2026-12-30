---
nrhp_ref: '91000707'
nrhp_refs_all:
- '91000707'
name: Silver Creek Ranger Station
state: washington
county: Pierce
county_slug: pierce
city: Crystal Mountain
address: WA 410 on eastern border of Mt. Rainier National Park, Mt. Baker--Snoqualmie National Forest
gers_id: a0b54dbb-23e3-4911-8289-7d2154ace94b
status: finished
publishable: true
held_reason: null
lon: -121.5356028
lat: 46.989401
eave_height_m: 2.9
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000707
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Cabin footprint. Fix: Log cabin vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 91000707 — Silver Creek Ranger Station

WA 410 on eastern border of Mt. Rainier National Park, Mt. Baker--Snoqualmie National Forest, Crystal Mountain, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `a0b54dbb-23e3-4911-8289-7d2154ace94b`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.5356028, 46.989401].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: small log ranger cabin steep roof. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Cabin footprint
5. Fix loop + re-judge — Log cabin vs photo

## Gaps / inferred

- Footprint larger complex

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Cabin footprint. Fix: Log cabin vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
