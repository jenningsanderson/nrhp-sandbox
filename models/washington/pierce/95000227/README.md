---
nrhp_ref: '95000227'
nrhp_refs_all:
- '95000227'
name: McIlvaine Apartments
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 920 S. 9th St.
gers_id: 75b9ea0c-244c-4560-a304-fc41f75827f6
status: finished
publishable: true
held_reason: null
lon: -122.4504632
lat: 47.2540618
eave_height_m: 11.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000227
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Apartments. Fix: Bands/bays vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000227 — McIlvaine Apartments

920 S. 9th St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `75b9ea0c-244c-4560-a304-fc41f75827f6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4504632, 47.2540618].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: 3-story brick apartments flat roof corner bays. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Apartments
5. Fix loop + re-judge — Bands/bays vs photo

## Gaps / inferred

- Bay windows simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Apartments. Fix: Bands/bays vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
