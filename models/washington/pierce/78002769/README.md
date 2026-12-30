---
nrhp_ref: '78002769'
nrhp_refs_all:
- '78002769'
name: Rhodes Medical Arts Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 740 St. Helens Ave.
gers_id: 52ffad0e-4edc-47a0-9106-ce15ae8063ed
status: finished
publishable: true
held_reason: null
lon: -122.4417442
lat: 47.2557987
eave_height_m: 54.0
total_height_m: 54.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002769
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
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Tower footprint. Fix: 17-story crown vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 78002769 — Rhodes Medical Arts Building

740 St. Helens Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `52ffad0e-4edc-47a0-9106-ce15ae8063ed`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4417442, 47.2557987].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7/photo: 17-story reinforced concrete Medical Arts pre-cast stone tile cladding, setback crown. Photo: tall light tower.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Tower footprint
5. Fix loop + re-judge — 17-story crown vs photo

## Gaps / inferred

- Footprint includes low neighbours; tower centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Tower footprint. Fix: 17-story crown vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
