---
nrhp_ref: '94001431'
nrhp_refs_all:
- '94001431'
name: Emmanuel Episcopal Church
state: washington
county: San Juan
county_slug: san_juan
city: Eastsound
address: Main St.
gers_id: ed93017d-f6b2-443c-8838-86b0fe24fee3
status: finished
publishable: true
held_reason: null
lon: -122.9076166
lat: 48.694293
eave_height_m: 3.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001431.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001431.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001431
quality:
  verdict: finished
  score: 3.73
  mean: 3.73
  footprint_fit: 3.44
  scores:
    massing: 3.8
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 3.44
    mean: 3.73
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/san_juan/index.yaml
---

# 94001431 — Emmanuel Episcopal Church

Main St., Eastsound, San Juan County, Washington.

Status **finished**. GERS `ed93017d-f6b2-443c-8838-86b0fe24fee3` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.9076166, 48.6942930. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) Continuation sheet #1 - Statement of Architectural Classification. Washington Page 3 Applicable National Register Criteria (Mark "x" in one or more boxes for the criteria qualifying the property for National Register listing.) _X_ A Property is associated with events that have made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. __ C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information important in prehistory or history. Crite
- Specified form: 1 stories, gable_y roof, shingle walls, eave 3.0 m, peak 7.2 m, features ['porch', 'tower', 'arch', 'special'].
- Footprint local 24.3x23.7 m, area 352 m2, bbox fill 0.61.

## Stages / judge summary
1. Footprint lock + massing (gable_y roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple.
3. Materials + refinement: shingle texture, foundation, cornice. Judge (same-agent) scores mean 3.61, footprint 3.44.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, rose window; regression-checked regular openings. Re-judge mean 3.73.

Verdict: PASS (mean 3.73, footprint fit 3.44); ships with quality noted.

## Gaps
- Footprint fill 0.61 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
