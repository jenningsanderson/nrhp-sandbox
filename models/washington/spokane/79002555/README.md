---
nrhp_ref: '79002555'
nrhp_refs_all:
- '79002555'
name: Cheney Interurban Depot
state: washington
county: Spokane
county_slug: spokane
city: Cheney
address: 505 2nd St.
gers_id: b906583d-4cda-416f-af7c-7356fa39e8d8
status: finished
publishable: true
held_reason: null
lon: -117.5749836
lat: 47.4880841
eave_height_m: 3.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002555.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002555.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002555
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
index: models/washington/spokane/index.yaml
---

# 79002555 — Cheney Interurban Depot

505 2nd St., Cheney, Spokane County, Washington.

Status **finished**. GERS `b906583d-4cda-416f-af7c-7356fa39e8d8` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.5749836, 47.4880841. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The depot is a single-story, rectangular building of brick construc- tion built on a native rubble foundation. The metal-tile roof which replaced the original asbestos shingles is a medium-pitched gable roof. An original single-stack chimney which straddled the ridgeline, has been torn down level with the roofline and the opening covered over. Four small gabled dormers which are slatted for ventilation, rise above the roof edge; two on either side of the ridgeline front and rear. One in brick was added under the gable overhang and a later one made of cement block extends beyond the roof all the way to the building in back.
- Specified form: 1 stories, hip roof, brick walls, eave 3.0 m, peak 7.2 m, features ['dormers', 'chimney'].
- Footprint local 21.7x20.1 m, area 336 m2, bbox fill 0.77.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.77, footprint 4.09.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.89.

Verdict: PASS (mean 3.89, footprint fit 4.09); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
