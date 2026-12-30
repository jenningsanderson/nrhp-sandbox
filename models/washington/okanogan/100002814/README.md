---
nrhp_ref: '100002814'
nrhp_refs_all:
- '100002814'
name: Fort Okanogan Interpretive Center
state: washington
county: Okanogan
county_slug: okanogan
city: Brewster
address: 14379 US 17
gers_id: e7f3df47-ae75-46d6-bc13-c4ef76c1379f
status: held
publishable: false
held_reason: Nomination photos not digitized; not photo-reviewed; Footprint fill 0.49
  in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred
  plain; ornament simplified
lon: -119.6783971
lat: 48.0980378
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002814
quality:
  verdict: held
  score: 3.34
  mean: 3.34
  footprint_fit: 2.96
  scores:
    massing: 3.55
    openings: 3.55
    features: 3.43
    materials: 3.2
    footprint: 2.96
    mean: 3.34
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/okanogan/index.yaml
---

# 100002814 — Fort Okanogan Interpretive Center

14379 US 17, Brewster, Okanogan County, Washington.

Status **held** — held: Nomination photos not digitized; not photo-reviewed; Footprint fill 0.49 in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred plain; ornament simplified. GERS `e7f3df47-ae75-46d6-bc13-c4ef76c1379f` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -119.6783971, 48.0980378. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) The Fort Okanogan Interpretive Center (FOIC) is located east of Brewster, Washington, on the Colville Indian Reservation. The Fort Okanogan Interpretive Center was dedicated on August 27, 1960, and interprets the history of the Fort Okanogan Trading post, in operation from 1811-1860. The parcel is covered in native plant habitat, surrounded by agricultural fields. These include Russian olive trees in the picnic area and yucca plants.
- Specified form: 2.0 stories, flat roof, concrete walls, eave 6.0 m, peak 6.5 m, features ['storefront'].
- Footprint local 66.5x17.4 m, area 565 m2, bbox fill 0.49.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2.0 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: concrete texture, foundation. Judge (same-agent) scores mean 3.15, footprint 2.96.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.27.
6. Secondary elevations + frieze; re-judge mean 3.34, ships held with quality noted.
Verdict: HELD (mean 3.34, footprint fit 2.96); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Footprint fill 0.49 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
