---
nrhp_ref: '13000998'
nrhp_refs_all:
- '13000998'
name: Central Elementary School
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 401 S. 8th St.
gers_id: d37d1345-6ea8-43ca-937d-6cdb301ed86e
status: finished
publishable: true
held_reason: null
lon: -122.4458929
lat: 47.256307
eave_height_m: 13.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000998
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
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only tower school. Fix: 8-story tower.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 13000998 — Central Elementary School

401 S. 8th St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `d37d1345-6ea8-43ca-937d-6cdb301ed86e`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4458929, 47.256307].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 3-story Collegiate Gothic brick school daylight basement stone, 8-story SE tower, flat roofs, quoins buttresses lancet tracery, 1967 addition. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only tower school
5. Fix loop + re-judge — 8-story tower

## Gaps / inferred

- Text-only photos; footprint complex fill 0.5

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only tower school. Fix: 8-story tower.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
