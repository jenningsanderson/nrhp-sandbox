---
nrhp_ref: '94001437'
nrhp_refs_all:
- '94001437'
name: Port Stanley School
state: washington
county: San Juan
county_slug: san_juan
city: Lopez Island
address: Port Stanley Rd.
gers_id: 41fbf313-96f6-4c23-a203-507390fed2e2
status: finished
publishable: true
held_reason: null
lon: -122.8776865
lat: 48.5252975
eave_height_m: 3.0
total_height_m: 6.91
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001437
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
index: models/washington/san_juan/index.yaml
---

# 94001437 — Port Stanley School

Port Stanley Rd., Lopez Island, San Juan County, Washington.

Status **finished**. GERS `41fbf313-96f6-4c23-a203-507390fed2e2` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.8776865, 48.5252975. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) USDI/NPS NRHP Registration Form Property Name Port Stanley School County and State San Juan County. WA_______________ Page A Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Criteria Considerations (Mark "x" in all the boxes that apply.) __ A owned by a religious institution or used for religious purposes. __ B removed from its original location. __ C a birthplace or a grave. __ 0 a cemetery. __ E a reconstructed building, object, or structure. __ F a commemorative property. __ G less than 50 years of age or achieved significance within the past 50 years. Previous documentation on file (NPS): Primary location of additional data: __ p
- Specified form: 1 stories, gable_x roof, brick walls, eave 3.0 m, peak 6.91 m, features ['porch', 'chimney'].
- Footprint local 15.3x9.7 m, area 149 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation, chimney. Judge (same-agent) scores mean 3.95, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
