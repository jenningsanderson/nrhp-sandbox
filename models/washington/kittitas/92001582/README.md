---
nrhp_ref: '92001582'
nrhp_refs_all:
- '92001582'
name: Chicago, Milwaukee, St. Paul & Pacific Railroad--Kittitas Depot
state: washington
county: Kittitas
county_slug: kittitas
city: Kittitas
address: Jct. of Railroad Ave. and Main St.
gers_id: d0c2be0f-97bd-4d4d-8494-ccb3d4d49c5d
status: finished
publishable: true
held_reason: null
lon: -120.4194444
lat: 46.9841122
eave_height_m: 3.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001582
quality:
  verdict: finished
  score: 3.89
  mean: 3.89
  footprint_fit: 4.09
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.09
    mean: 3.89
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kittitas/index.yaml
---

# 92001582 — Chicago, Milwaukee, St. Paul & Pacific Railroad--Kittitas Depot

Jct. of Railroad Ave. and Main St., Kittitas, Kittitas County, Washington.

Status **finished**. GERS `d0c2be0f-97bd-4d4d-8494-ccb3d4d49c5d` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.4194444, 46.9841122. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The depot is representative of one property type (depots) of historic resource included in the Milwaukee Road right-of-way, Vantage to Hyak corridor. Remnants of other railroad buildings and structures within the Kittitas Yard include a water tower, water tower foundation, foundation of an electrical substation, and three intact (though severely altered) operators' cottages historically associated with the substation. In addition, a small, intact tool shed and motor car storage building stands immediately west of the depot. The depot appears eligible for inclusion in the National Register of Historic Places (NRHP). Removal and deterioration of original Milwaukee Road buildings and dismantling of the tracks through Kittitas, together with degradation of the Kittitas Yard's associative historic characteristics, precludes the property from potential National Register eligibility as an histo
- Specified form: 1 stories, hip roof, brick walls, eave 3.0 m, peak 7.2 m, features ['porch', 'bay_window'].
- Footprint local 22.1x12.7 m, area 216 m2, bbox fill 0.77.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation. Judge (same-agent) scores mean 3.77, footprint 4.09.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.89.

Verdict: PASS (mean 3.89, footprint fit 4.09); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
