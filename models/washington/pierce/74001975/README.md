---
nrhp_ref: '74001975'
nrhp_refs_all:
- '74001975'
name: Union Passenger Station
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1713 Pacific Ave.
gers_id: c2cd9dfa-fe53-49d5-8175-dfb8037afe62
status: finished
publishable: true
held_reason: null
lon: -122.4361372
lat: 47.2462006
eave_height_m: 11.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001975.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001975.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001975
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.0
  scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Dome read weak in render. Fix: Dome/rotunda
    vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 74001975 — Union Passenger Station

1713 Pacific Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `c2cd9dfa-fe53-49d5-8175-dfb8037afe62`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4361372, 47.2462006].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Union Station brick Beaux Arts great copper dome arched entry/wings. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Dome read weak in render
5. Fix loop + re-judge — Dome/rotunda vs photo

## Gaps / inferred

- Dome as cone; footprint site huge

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Dome read weak in render. Fix: Dome/rotunda vs photo.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 2.0} (mean 3.0). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
