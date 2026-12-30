---
nrhp_ref: '13000997'
nrhp_refs_all:
- '13000997'
name: Pend Oreille County Courthouse
state: washington
county: Pend Oreille
county_slug: pend_oreille
city: Newport
address: 625 W. 4th St.
gers_id: b0ab405b-924c-4fea-b96a-d9506e1bd2af
status: finished
publishable: true
held_reason: null
lon: -117.0480438
lat: 48.1777664
eave_height_m: 6.18
total_height_m: 6.68
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000997
quality:
  verdict: finished
  score: 3.65
  mean: 3.65
  footprint_fit: 5.0
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.15
    materials: 3.2
    footprint: 5.0
    mean: 3.65
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pend_oreille/index.yaml
---

# 13000997 — Pend Oreille County Courthouse

625 W. 4th St., Newport, Pend Oreille County, Washington.

Status **finished**. GERS `b0ab405b-924c-4fea-b96a-d9506e1bd2af` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.0480438, 48.1777664. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current cond ition of the property.) See continuation sheet, pg 1 [ PEND OREILLE COUNTY COURTHOUSE I PEND OREILLE, WA I Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Architecture X A Property is associated with events that have made a significant contribution to the broad patterns Politics / Government of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Cultural Affiliation E a reconstructed building, object, or structure. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in preparing this form.) See continuation sheet, pg 19 Previous documentation on file (NPS): Pr
- Specified form: 2 stories, flat roof, brick walls, eave 6.18 m, peak 6.68 m, features [].
- Footprint local 27.2x16.8 m, area 457 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.53, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.65.

Verdict: PASS (mean 3.65, footprint fit 5.0); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
