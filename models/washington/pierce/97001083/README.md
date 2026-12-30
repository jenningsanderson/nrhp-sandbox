---
nrhp_ref: '97001083'
nrhp_refs_all:
- '97001083'
name: Woodbrook Hunt Club
state: washington
county: Pierce
county_slug: pierce
city: Lakewood
address: 6122 150th St. SW
gers_id: fbc82a4c-fdf8-4878-96b0-adf0dc51eb76
status: finished
publishable: true
held_reason: null
lon: -122.5223508
lat: 47.1199739
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001083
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
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Club complex. Fix: Porch vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 97001083 — Woodbrook Hunt Club

6122 150th St. SW, Lakewood, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `fbc82a4c-fdf8-4878-96b0-adf0dc51eb76`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5223508, 47.1199739].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Woodbrook clubhouse low gable wraparound porch chimney. S7 cached; footprint includes kennels/grounds.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Club complex
5. Fix loop + re-judge — Porch vs photo

## Gaps / inferred

- Complex unified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Club complex. Fix: Porch vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
