---
nrhp_ref: 05000920
nrhp_refs_all:
- 05000920
name: Hillyard High School
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 5313 N. Regal St.
gers_id: 0ee5f590-f2f0-49e8-a371-563e1e6663d4
status: finished
publishable: true
held_reason: null
lon: -117.368475
lat: 47.7062891
eave_height_m: 12.21
total_height_m: 12.71
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000920.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000920.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000920
quality:
  verdict: finished
  score: 4.01
  mean: 4.01
  footprint_fit: 4.44
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.44
    mean: 4.01
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 05000920 — Hillyard High School

5313 N. Regal St., Spokane, Spokane County, Washington.

Status **finished**. GERS `0ee5f590-f2f0-49e8-a371-563e1e6663d4` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3684750, 47.7062891. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET Hlllyard High School SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark V in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) EDUCATION X A Property is associated with events that have COMMERCE made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. __ C Property embodies the distinctive characteristics Period of Significance of a type, period, or method of construction or represents the work of a master, or possesses high 1912-1949 artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Propert
- Specified form: 3 stories, flat roof, brick walls, eave 12.21 m, peak 12.71 m, features ['tower', 'cupola', 'chimney', 'arch'].
- Footprint local 26.7x46.4 m, area 1065 m2, bbox fill 0.86.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.89, footprint 4.44.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.01.

Verdict: PASS (mean 4.01, footprint fit 4.44); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
