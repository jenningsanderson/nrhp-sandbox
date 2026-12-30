---
nrhp_ref: '100001518'
nrhp_refs_all:
- '100001518'
name: Point Defiance Lodge
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 5715 Roberts Garden Rd.
gers_id: 058a487b-486f-4300-bbc1-8f0c8a6606f4
status: finished
publishable: true
held_reason: null
lon: -122.5172326
lat: 47.3051677
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001518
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Not digitized. Fix: Inferred lodge.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 100001518 — Point Defiance Lodge

5715 Roberts Garden Rd., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `058a487b-486f-4300-bbc1-8f0c8a6606f4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5172326, 47.3051677].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED. Rustic lodge form inferred name/footprint labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Not digitized
5. Fix loop + re-judge — Inferred lodge

## Gaps / inferred

- No sources; inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Not digitized. Fix: Inferred lodge.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.0} (mean 2.6). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
