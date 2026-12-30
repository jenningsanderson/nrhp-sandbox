---
nrhp_ref: '76001902'
nrhp_refs_all:
- '76001902'
name: Pantages Theatre
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 901 and 909 Broadway
gers_id: 7548e06f-e15f-47cb-9757-c21ab7ffe023
status: finished
publishable: true
held_reason: null
lon: -122.4401991
lat: 47.254717
eave_height_m: 17.6
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001902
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
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Theatre marquee. Fix: Bands/penthouse vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 76001902 — Pantages Theatre

901 and 909 Broadway, Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `7548e06f-e15f-47cb-9757-c21ab7ffe023`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4401991, 47.254717].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Pantages theatre/office block 5 stories light masonry marquee corner. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Theatre marquee
5. Fix loop + re-judge — Bands/penthouse vs photo

## Gaps / inferred

- Marquee/signage omitted; footprint merged

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Theatre marquee. Fix: Bands/penthouse vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
