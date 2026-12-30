---
nrhp_ref: '95000805'
nrhp_refs_all:
- '95000805'
name: Okanogan County Courthouse
state: washington
county: Okanogan
county_slug: okanogan
city: Okanogan
address: 149 N. Third Ave.
gers_id: b7733130-0e94-4b15-bb1a-bdadfab5f3d1
status: finished
publishable: true
held_reason: null
lon: -119.5813013
lat: 48.3653604
eave_height_m: 9.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000805
quality:
  verdict: finished
  score: 3.95
  mean: 3.95
  footprint_fit: 4.13
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.13
    mean: 3.95
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/okanogan/index.yaml
---

# 95000805 — Okanogan County Courthouse

149 N. Third Ave., Okanogan, Okanogan County, Washington.

Status **finished**. GERS `b7733130-0e94-4b15-bb1a-bdadfab5f3d1` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -119.5813013, 48.3653604. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) Okanogan County Courthouse Qkanogan/ WA Name of Property County and State 8. Statement of Significance Applicable National Register Criteria 'Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing.) Architecture 13 A Property is associated with events that have made a significant contribution to the broad patterns of Politics/Government our history. H C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack Period of Significance individual distinction. 1915 through 1950 D D Property has yielded, or is 
- Specified form: 3 stories, hip roof, stucco walls, eave 9.0 m, peak 12.2 m, features ['tower', 'dome', 'cupola', 'dormers'].
- Footprint local 56.1x23.4 m, area 1027 m2, bbox fill 0.78.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: stucco texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.83, footprint 4.13.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.95.

Verdict: PASS (mean 3.95, footprint fit 4.13); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
