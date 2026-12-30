---
nrhp_ref: '98001227'
nrhp_refs_all:
- '98001227'
name: Otis Hotel
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1101-1109 W. First
gers_id: 0b8623db-8f84-416d-9e44-eb6279fd4d08
status: finished
publishable: true
held_reason: null
lon: -117.428476
lat: 47.6562195
eave_height_m: 17.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001227
quality:
  verdict: finished
  score: 4.07
  mean: 4.07
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 5.0
    mean: 4.07
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 98001227 — Otis Hotel

1101-1109 W. First, Spokane, Spokane County, Washington.

Status **finished**. GERS `0b8623db-8f84-416d-9e44-eb6279fd4d08` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4284760, 47.6562195. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets). H A Property is associated with events that have made a significant contribution to the broad patterns of our history. n B Property is associated with the lives of persons significant hi our past. H C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. n D Property has yielded, or is likely to yield, information important hi prehistory or history. Criteria Considerations (Mark "x" in all the boxes that apply). n A owned by a religious institution or used for religious purposes. n B removed from its original location n C a birthplace or a grave. n D a cemetery. n E a reconstructed 
- Specified form: 5 stories, flat roof, brick walls, eave 17.0 m, peak 17.5 m, features ['dome', 'storefront'].
- Footprint local 47.4x30.9 m, area 1467 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 5 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.95, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
