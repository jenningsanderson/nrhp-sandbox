---
nrhp_ref: '78002768'
nrhp_refs_all:
- '78002768'
name: Pacific Brewing and Malting Company
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: S. 25th St. between C St. and Jefferson Ave.
gers_id: 363de942-6b8c-4388-bda0-d6e65b09f4d1
status: finished
publishable: true
held_reason: null
lon: -122.4378744
lat: 47.2379233
eave_height_m: 10.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002768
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
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Brewery complex. Fix: Tower/wing vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 78002768 — Pacific Brewing and Malting Company

S. 25th St. between C St. and Jefferson Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `363de942-6b8c-4388-bda0-d6e65b09f4d1`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4378744, 47.2379233].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: brick brewery tall brewhouse block + lower long wing arched openings. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Brewery complex
5. Fix loop + re-judge — Tower/wing vs photo

## Gaps / inferred

- Complex simplified; footprint huge

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Brewery complex. Fix: Tower/wing vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
