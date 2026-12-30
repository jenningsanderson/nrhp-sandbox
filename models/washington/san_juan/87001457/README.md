---
nrhp_ref: '87001457'
nrhp_refs_all:
- '87001457'
name: Crow Valley School
state: washington
county: San Juan
county_slug: san_juan
city: Eastsound
address: Crow Valley Rd.
gers_id: 95cf65fd-e38a-402f-99b7-9aa8cfbe1fd0
status: finished
publishable: true
held_reason: null
lon: -122.9466726
lat: 48.6676757
eave_height_m: 3.0
total_height_m: 6.33
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001457.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001457.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001457
quality:
  verdict: finished
  score: 4.0
  mean: 4.0
  footprint_fit: 4.94
  scores:
    massing: 3.8
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.94
    mean: 4.0
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/san_juan/index.yaml
---

# 87001457 — Crow Valley School

Crow Valley Rd., Eastsound, San Juan County, Washington.

Status **finished**. GERS `95cf65fd-e38a-402f-99b7-9aa8cfbe1fd0` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.9466726, 48.6676757. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Crow Valley School is a one-story, wood frame, gable roof schoolhouse located in rural western Orcas Island (between Eastsound and West Sound) in the foothills of Turtleback Mountain. The rectangular one-story schoolhouse measures 40 feet six inches by 22 feet four inches and is covered with the original horizontal bevelled siding fastened with cut nails. The gable roof is covered with the original hand split shingles, and the original corbelled brick chimney rises atop the ridge at the rear. The side walls are lighted by four windows and two more windows flank the front entry. All windows are original four-over-four double-hung wood sash, and all but one retain batten shutters. (The missing shutter is in storage.) The windows are framed by simple wood surrounds.
- Specified form: 1 stories, gable_y roof, brick walls, eave 3.0 m, peak 6.33 m, features ['porch', 'chimney'].
- Footprint local 13.1x7.9 m, area 102 m2, bbox fill 0.98.

## Stages / judge summary
1. Footprint lock + massing (gable_y roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation, chimney. Judge (same-agent) scores mean 3.88, footprint 4.94.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.0.

Verdict: PASS (mean 4.0, footprint fit 4.94); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
