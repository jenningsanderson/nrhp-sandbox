---
nrhp_ref: '01001162'
nrhp_refs_all:
- '01001162'
name: Tacoma Building
state: washington
county: San Juan
county_slug: san_juan
city: Tacoma
address: 1015-1021 A St.
gers_id: 1f2aac91-4d0b-4135-a380-ad629456c744
status: held
publishable: false
held_reason: Index county San Juan but building/address/photo are Tacoma, Pierce County;
  census mismatch flagged, model ships held; Unseen elevations inferred plain; ornament
  simplified
lon: -122.4368692
lat: 47.2539054
eave_height_m: 34.0
total_height_m: 34.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001162
quality:
  verdict: held
  score: 3.7
  mean: 3.7
  footprint_fit: 2.4
  scores:
    massing: 4.1
    openings: 4.0
    features: 4.3
    materials: 3.7
    footprint: 2.4
    mean: 3.7
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/san_juan/index.yaml
---

# 01001162 — Tacoma Building

1015-1021 A St., Tacoma, San Juan County, Washington.

Status **held** — held: Index county San Juan but building/address/photo are Tacoma, Pierce County; census mismatch flagged, model ships held; Unseen elevations inferred plain; ornament simplified. GERS `1f2aac91-4d0b-4135-a380-ad629456c744` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.4368692, 47.2539054. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet TACOMA BUILDING PEIRCE COUNTY, WA 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ___ARCHITECTURE______ _X _ A Property is associated with events that INDUSTRY have made a significant contribution to the broad patterns of our history. X _ C Property embodies the distinctive Period of Significance characteristics of a type, period, or 1910-1971 method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual Significant Dates distinction. __1910_____ 1957 D Property has yielded
- Specified form: 10 stories, flat roof, brick walls, eave 34.0 m, peak 34.5 m, features ['tower', 'balcony', 'storefront', 'arch', 'columns'].
- Footprint local 31.8x31.5 m, area 970 m2, bbox fill 0.97.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 10 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.51, footprint 2.4.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.63.
6. Secondary elevations + frieze; re-judge mean 3.7, ships held with quality noted.
Verdict: HELD (mean 3.7, footprint fit 2.4); ships with quality noted.

## Gaps
- Index county San Juan but building/address/photo are Tacoma, Pierce County; census mismatch flagged, model ships held
- Unseen elevations inferred plain; ornament simplified
