---
nrhp_ref: '82000215'
name: Johnson, J. M., House
state: idaho
county: ada
city: Boise
address: 1002 Franklin
gers_id: 4ffdac85-732b-4e67-aa89-0dc2d490d1e9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.201481875
lat: 43.621730575
eave_height_m: 3.7
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000215
sculpt: sculpt.py
anchor:
  lon: -116.201481875
  lat: 43.621730575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004485eae6e20c5dc0fb511e2796cf4540a3563d05e50c5dc0b842b34698cf4540e3f7db43e70c5dc07f98ce9893cf4540d208ec20e50c5dc086ebac7191cf45404485eae6e20c5dc0fb511e2796cf4540
  bbox:
  - -116.2016153
  - 43.6216261
  - -116.201349
  - 43.6218346
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000215 — Johnson, J. M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"single-story Queen Anne cottage approximately square, gabled main block parallel Hays, gabled ell lower ridge streetward left front, outset corner porch diagonal curved wall, flanking beveled bays, hipped side porch Eleventh, shingled gables flared edges, round porch posts, shiplap". Photo corner.

## Match decision

Chosen 4ffdac85 v2 dist10.9 area245m2, 12.8x19.3m NW corner of 11th/Hays; 67f5e83e SE across streets rejected. Depth merges rear sections, hence too-big; square cottage inset front with plinth.
Anchor = footprint ring vertex-mean (-116.201481875, 43.621730575), never the NRHP point
(-116.20128887299995, 43.62165971500008).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.7 m / total 7.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.86, 0.82, 0.72, 1], roof [0.3, 0.29, 0.27, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Curved corner wall as diagonal porch; stained glass plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 2/3/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: steep gabled main block and ell flattened; outset corner porch with curved wall barely reads
footprintProblem: too-big

Single-story cottage form, shiplap/clapboard walls and some porch columns are present. Roof pitch and gable character are much weaker than the photo, flanking beveled bays and shingled flared gables are lost, and the too-big footprint caps the verdict.

Fix round (stage-5, one round, scores/verdict unchanged): main/ell/porch gable pitches steepened to total height, gables shingle-tone; curved corner-porch wall added; flanking bay bevel sash seated. Too-big cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: outset corner porch with curved wall and flanking beveled bays remain muddled in the front composition
footprintProblem: too-big

Candidate byte-identical to stage-5. Steepened main/ell/porch gables, shingle-tone gables, curved corner-porch wall and bay bevel sash verified; too-big footprint caps the verdict at HELD.
