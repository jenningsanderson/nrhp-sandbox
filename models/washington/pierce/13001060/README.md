---
nrhp_ref: '13001060'
nrhp_refs_all:
- '13001060'
name: Point Defiance Streetcar Station
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 5801 Trolley Ln.
gers_id: 28c213aa-f19c-48c4-bcfd-a9f2e7c92b2d
status: finished
publishable: true
held_reason: null
lon: -122.517561
lat: 47.3073915
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001060
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.4
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Not digitized. Fix: Inferred station.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 13001060 — Point Defiance Streetcar Station

5801 Trolley Ln., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `28c213aa-f19c-48c4-bcfd-a9f2e7c92b2d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.517561, 47.3073915].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED. Streetcar station form inferred name labelled; footprint site fill 0.41.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Not digitized
5. Fix loop + re-judge — Inferred station

## Gaps / inferred

- No sources; inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Not digitized. Fix: Inferred station.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 2.0} (mean 2.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
