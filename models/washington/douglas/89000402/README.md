---
nrhp_ref: '89000402'
nrhp_refs_all:
- '89000402'
name: Smith Hospital and Douglas County Press Building
state: washington
county: Douglas
county_slug: douglas
city: Waterville
address: 109 N. Chelan
gers_id: 3077609b-42b6-46ca-9d52-998c5ee45390
status: finished
publishable: true
held_reason: null
lon: -120.0710344
lat: 47.6480965
eave_height_m: 4.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000402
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
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Three-part complex. Fix: Hip+arch+storefront
    panel.'
sculpt: sculpt.py
index: models/washington/douglas/index.yaml
---

# 89000402 — Smith Hospital and Douglas County Press Building

109 N. Chelan, Waterville, Douglas County, Washington.

Status **finished** (ship everything, quality noted). GERS `3077609b-42b6-46ca-9d52-998c5ee45390`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.0710344, 47.6480965].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 1-story three-part brick complex; hospital 30x30ft hip roof arched windows round-arch entry 1913 corbelled cornice; press storefront display bays; annex arched windows. Photo: brick hospital arch entry + storefront.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Three-part complex
5. Fix loop + re-judge — Hip+arch+storefront panel

## Gaps / inferred

- Three parts unified in footprint; storefront panel simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Three-part complex. Fix: Hip+arch+storefront panel.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
