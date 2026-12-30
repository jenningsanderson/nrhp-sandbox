---
nrhp_ref: '97000319'
nrhp_refs_all:
- '97000319'
name: Opera House and I. O. O. F. Lodge
state: washington
county: Stevens
county_slug: stevens
city: Colville
address: 151 W. 1st Ave.
gers_id: 11466201-846a-4538-9722-7e1a37abbf93
status: finished
publishable: true
held_reason: null
lon: -117.9066762
lat: 48.5441579
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000319
quality:
  verdict: finished
  score: 4.04
  mean: 4.04
  footprint_fit: 4.96
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 4.96
    mean: 4.04
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/stevens/index.yaml
---

# 97000319 — Opera House and I. O. O. F. Lodge

151 W. 1st Ave., Colville, Stevens County, Washington.

Status **finished**. GERS `11466201-846a-4538-9722-7e1a37abbf93` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.9066762, 48.5441579. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheets. USDI/NPS NRHP Registration Form Property Name Colville Opera House & Odd Fel'lows Ha I I Stevens, WA County and State Page _3_ Applicable National Register Criteria (Hark Mx" in one or more boxes for the criteria qualifying the property for National Register listing.) _x_ A Property is associated with events that have made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. _X_ C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a, master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is l
- Specified form: 3 stories, flat roof, clapboard walls, eave 10.2 m, peak 10.7 m, features ['balcony'].
- Footprint local 27.1x19.0 m, area 510 m2, bbox fill 0.99.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: clapboard texture, foundation, cornice. Judge (same-agent) scores mean 3.92, footprint 4.96.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.04.

Verdict: PASS (mean 4.04, footprint fit 4.96); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
