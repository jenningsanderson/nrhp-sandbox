---
nrhp_ref: '85000325'
name: Aztec Motor Company Building
state: new-mexico
county: san_juan
city: Aztec
address: 301 S. Main
gers_id: f38dfd24-c136-49b0-b0e9-8035d96f96a2
overture_version: 1
status: finished
held_reason: null
lon: -108.00000435000001
lat: 36.8187986
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000325
sculpt: sculpt.py
anchor:
  lon: -108.00000435000001
  lat: 36.8187986
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d019074d01005bc065f5b3fdd0684240c43d3b8501005bc0f7651f1acc684240fb7376d7feff5ac0500d45cbcb6842400750429ffeff5ac0bf9cd9aed0684240d019074d01005bc065f5b3fdd0684240
  bbox:
  - -108.0000928
  - 36.8187193
  - -107.9999159
  - 36.8188779
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000325 — Aztec Motor Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed. Aztec Motor Co. 301 S. Main c.1906, intact single-story Decorative Brick commercial, stone foundation, common bond brick, original fixed store windows with transom, door with sidelights, single side door with sidelight + splayed segmental arch projecting cap, decorative brick cornice, across Main from American Hotel. Photo: wide storefront glass left, sign band, parapet, lower annex right.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `f38dfd24-c136-49b0-b0e9-8035d96f96a2` v1, score 25.3, dist 14.7 m,
area 250.4 m², sources OpenStreetMap.
Assumptive nearest <=25m: 250m2 footprint 14.7m west of point, west side of Main St opposite American Hotel (300 S. Main) as documented; score 25.3, road evidence Main St. Anchor unverified.
Anchor = footprint ring vertex-mean (-108.00000435000001, 36.8187986), never the NRHP point
(-107.99976883499994, 36.818874605000076).

## Model / stages / palette / heights

1. Massing: single-story brick commercial block, flat parapet roof.
2. Openings/features: fixed store windows with transoms, main + side doors with sidelights.
3. Refinement: decorative cornice/sign band, segmental arch caps, stone foundation band.

Heights eave 4.6 m / total 5.4 m: Single story + parapet from Section 7/photo.
Gaps/inference: Sign lettering not modelled; annex in photo treated as part of block.

## Judge reviews

# Independent judge — 85000325 Aztec Motor Company Building (san_juan, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85000325-render.png`, 4 azimuths; stage-2 render `85000325-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/4/3/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Lower annex in photo merged into the main block and sign band lettering absent
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Single-story brick commercial block with fixed store windows/transoms and sidelight doors matches Section 7 and photo storefront well. Weaknesses: parapet is a thick slab, side arched windows look invented, decorative brick cornice is only a band.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: segmental arch caps and stone foundation present as bands; 'AZTEC MOTOR CO' sign and projecting sign absent. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.
