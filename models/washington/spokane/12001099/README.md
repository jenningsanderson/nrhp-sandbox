---
nrhp_ref: '12001099'
nrhp_refs_all:
- '12001099'
name: City Ramp Garage
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 430 W. 1st Ave.
gers_id: 24f9a0e5-140d-4025-9588-8a3f3c3db777
status: finished
publishable: true
held_reason: null
lon: -117.4191109
lat: 47.6569097
eave_height_m: 20.4
total_height_m: 20.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001099
quality:
  verdict: finished
  score: 3.54
  mean: 3.54
  footprint_fit: 3.86
  scores:
    massing: 3.55
    openings: 3.55
    features: 3.56
    materials: 3.2
    footprint: 3.86
    mean: 3.54
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 12001099 — City Ramp Garage

430 W. 1st Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `24f9a0e5-140d-4025-9588-8a3f3c3db777` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4191109, 47.6569097. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET NPS Form 10-900a OMB No. 1024-0018 (Rev. 8-86) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet city ramp garage Spokane County, Washington Section number Page 1 of 5 NARRATIVE DESCRIPTION The City Ramp Garage in downtown Spokane, Washington was built in 1928 is a six-story-and-basement fireproof reinforced, concrete structure with a flat roof, a large recessed drive-in garage lobby, gasoline pumps and pump islands, and parking stall spaces in the basement and upper floors. It was originally constructed to house more than 350 automobiles. The building’s exterior has a vertical emphasis with tall concrete pilasters interspersed by recessed bays which are clad with tan-colored brick veneer. The brick veneer walls are punctuated by multi
- Specified form: 6 stories, flat roof, brick walls, eave 20.4 m, peak 20.9 m, features ['storefront', 'columns', 'special'].
- Footprint local 47.0x37.8 m, area 1268 m2, bbox fill 0.71.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 6 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.35, footprint 3.86.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.47.
6. Secondary elevations + frieze; re-judge mean 3.54, ships held with quality noted.
Verdict: PASS (mean 3.54, footprint fit 3.86); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Footprint fill 0.71 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
