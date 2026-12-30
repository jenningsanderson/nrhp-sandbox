---
nrhp_ref: '10000254'
nrhp_refs_all:
- '10000254'
name: Masonic Hall- Port Orchard
state: washington
county: Kitsap
county_slug: kitsap
city: Port Orchard
address: 202 Sidney Ave
gers_id: e6c9c3d6-b9bc-4ec2-9a9b-1dc651cebcfc
status: finished
publishable: true
held_reason: null
lon: -122.6365573
lat: 47.5410471
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000254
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
index: models/washington/kitsap/index.yaml
---

# 10000254 — Masonic Hall- Port Orchard

202 Sidney Ave, Port Orchard, Kitsap County, Washington.

Status **finished**. GERS `e6c9c3d6-b9bc-4ec2-9a9b-1dc651cebcfc` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.6365573, 47.5410471. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET Masonic Hall - Port Orchard KITSAP COUNTY. A Sketch map for historic districts and properties having large acreage or numerous resources. Additional items (Check with the SHPO or FPO for any additional items.) Property Owner (Complete this item at the request of the SHPO or FPO.)____________________ name Sidney Museum and Arts Association_______________________ street & number 202 Sidney Ave.______ telephone 360-876-3693 city or town Port Orchard__________ state WA zip code 98366 MNPS Form 10-900a OMB No. 1024-0018 (Rev. 8-86) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet - MASONIC HALL - PORT ORCHARD KITSAP COUNTY, WASHINGTON Section number 7 Page 1 of 3 NARRATIVE DESCRIPTION The Port Orchard Masonic Hall, built in 1908, stands on
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['dormers', 'chimney'].
- Footprint local 22.3x10.9 m, area 242 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.95, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
