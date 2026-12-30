---
nrhp_ref: '95000807'
nrhp_refs_all:
- '95000807'
name: Rickey Block
state: washington
county: Stevens
county_slug: stevens
city: Colville
address: 230 S. Main St.
gers_id: 50c76810-147a-4680-83e8-d907be3b67b1
status: finished
publishable: true
held_reason: null
lon: -117.9062755
lat: 48.5430013
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000807
quality:
  verdict: finished
  score: 4.06
  mean: 4.06
  footprint_fit: 4.94
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.94
    mean: 4.06
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/stevens/index.yaml
---

# 95000807 — Rickey Block

230 S. Main St., Colville, Stevens County, Washington.

Status **finished**. GERS `50c76810-147a-4680-83e8-d907be3b67b1` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.9062755, 48.5430013. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) USDI/NPS NRHP Registration Form Property Name Rickey Block County and State Stevene County. WA Page J5. _X_ A Property is associated with events that have made a significant contribution to the broad patterns of our history. X B Property is associated with the lives of persons significant in our past. __ C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information important in prehistory or history. Criteria Considerations (Mark "x" in all the boxes that apply.) __ A owned by a religious institution or used for religious purpo
- Specified form: 3 stories, flat roof, brick walls, eave 10.2 m, peak 10.7 m, features ['chimney', 'storefront'].
- Footprint local 37.2x22.1 m, area 809 m2, bbox fill 0.99.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.94, footprint 4.94.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.06.

Verdict: PASS (mean 4.06, footprint fit 4.94); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
