---
nrhp_ref: '77000726'
name: Budd, Charles H., House
state: minnesota
county: chippewa
city: Montevideo
address: 219 N. 3rd St.
gers_id: a3ef9fd4-9293-416d-8240-1b96561b5bd3
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive 24.0/16.0m'
lon: -95.7233515
lat: 44.9475355
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000726
sculpt: sculpt.py
anchor:
  lon: -95.7233515
  lat: 44.9475355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000630b410e4aee57c000c8091346794640abd1ab014aee57c0eb8cef8b4b79464038f6ecb94cee57c08c84b69c4b794640f12f82c64cee57c0a1bfd02346794640630b410e4aee57c000c8091346794640
  bbox:
  - -95.723436
  - 44.947451
  - -95.723267
  - 44.94762
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive 24.0/16.0m'
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000726 — Budd, Charles H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1909 Budd House: vernacular Queen Anne, 2.5 stories on rusticated limestone base, full wrap-around colonnaded porch, two-story semicircular projecting bay on front (east) facade, shingles/wood spindles/stone/brick materials, hipped roof symmetry broken by central dormer on each facade. Section 7 read; Photos PDF viewed (east facade with porch and curved bay).

## Match decision

Chosen GERS `a3ef9fd4-9293-416d-8240-1b96561b5bd3` v3, score 24.0, dist 16.0 m,
area 243.3 m², sources OpenStreetMap, Microsoft ML Buildings, margin 12.3 over next candidate.
Assumptive match: nearest footprint 16.0 m west of NRHP point on N 3rd St, score 24.0, area 243.3 m2, margin 12.3; large 18.6x13.2 m house footprint with porch fits documented massing. Identity_held flagged.
Anchor = footprint ring vertex-mean (-95.7233515, 44.9475355), never the NRHP point
(-95.72309067699996, 44.947383167000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.6×13.4 m frame (u at -90°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 7.0 m / total 10.2 m. Eave 7.0 m / hip total 10.2 m from 2.5 stories and photo proportion.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 77000726 Budd, Charles H., House

Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: the two-story semicircular front bay carries no windows of its own (front windows sit on the flat wall behind it) and the porch roof does not wrap continuously around the colonnaded porch
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

2.5-story hipped block, curved front bay, wrap porch deck/columns/rail, central and side dormers, rusticated limestone base and chimney capture the documented Queen Anne form; wall colour is paler than the shingled upper story in the photo. Identity is assumptive (score 24.0, nearest on N 3rd St), hence unsure-match. Regression/detail: stage-3 = candidate; flat-wall windows regular, dormers/chimney as documented, no invented signage.
