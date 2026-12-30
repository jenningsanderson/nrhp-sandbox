---
nrhp_ref: '100000946'
nrhp_refs_all:
- '100000946'
name: Franklin Elementary School
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 2627 E. 17th Ave.
gers_id: 309ff1e4-0585-46af-b410-67b03440a16f
status: held
publishable: false
held_reason: Nomination photos not digitized; not photo-reviewed; Footprint fill 0.58
  in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred
  plain; ornament simplified
lon: -117.3717778
lat: 47.6405509
eave_height_m: 7.31
total_height_m: 7.81
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000946.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000946.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000946
quality:
  verdict: held
  score: 3.46
  mean: 3.46
  footprint_fit: 3.33
  scores:
    massing: 3.55
    openings: 3.55
    features: 3.69
    materials: 3.2
    footprint: 3.33
    mean: 3.46
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100000946 — Franklin Elementary School

2627 E. 17th Ave., Spokane, Spokane County, Washington.

Status **held** — held: Nomination photos not digitized; not photo-reviewed; Footprint fill 0.58 in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred plain; ornament simplified. GERS `309ff1e4-0585-46af-b410-67b03440a16f` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3717778, 47.6405509. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) Site Franklin Elementary School is in the southeast quadrant of the City of Spokane, within the Altamont Neighborhood, at the northwest corner of 17th Avenue and Mt. The two-story 1909 red brick building and 1953 addition fronts on the north side of 17th Avenue and is set back behind several large evergreen trees. The surrounding single-family neighborhood consists of smaller bungalows and cottages built between 1900 and 1980, with the bulk built in the mid-1940s to mid-1950s. Two lots across 17th Avenue, opposite the historic school, are owned by the District and used for parking.
- Specified form: 2 stories, flat roof, brick walls, eave 7.31 m, peak 7.81 m, features ['chimney', 'columns', 'bay_window'].
- Footprint local 107.6x55.8 m, area 3495 m2, bbox fill 0.58.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.27, footprint 3.33.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.39.
6. Secondary elevations + frieze; re-judge mean 3.46, ships held with quality noted.
Verdict: HELD (mean 3.46, footprint fit 3.33); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Footprint fill 0.58 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
