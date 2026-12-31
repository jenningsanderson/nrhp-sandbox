---
nrhp_ref: '82000193'
name: R. K. Davis House
state: idaho
county: ada
city: Boise
address: 1016 Franklin St.
gers_id: 7ad13da6-66b2-4e0f-9fc3-fbe48a75f088
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.201712925
lat: 43.621868175
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000193.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000193.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000193
sculpt: sculpt.py
anchor:
  lon: -116.201712925
  lat: 43.621868175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b1a94e62eb0c5dc0e2372adc97cf4540c4c1eff0e80c5dc0bfaf366b95cf454090ce0a56e60c5dc093324ee89acf454030d406cce80c5dc07afeb4519dcf4540b1a94e62eb0c5dc0e2372adc97cf4540
  bbox:
  - -116.2018667
  - 43.6217474
  - -116.2015586
  - 43.6219885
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

# 82000193 — R. K. Davis House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"large two-story frame house, squarish classical body, pyramidal hipped roof with symmetrically placed gabled wall dormers front and sides, Tuscan-columned pedimented portico left-of-center, curved porch offset to right, clapboards first story and shaped shingles in bands second, broad fascia between stories, beveled bays on sidewalls squared above under dormers, low shed roof over kitchen-pantry left rear (photo from west)"

## Match decision

Point-in outline 14.8x22.7 m wider than the squarish house plus curved porch in the photo, conflating side mass; house inset at photo scale with demoted plinth remainder. Neighbouring outlines 9-21 m away rejected.
Chosen GERS 7ad13da6-66b2-4e0f-9fc3-fbe48a75f088 v2 score 90.0 dist 0.0 m
area 327.2 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.201712925, 43.621868175), never the NRHP point
(-116.20178222499999, 43.62184324100008).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 7.0 m / total 10.6 m from documented dimensions
where given and photo proportion. Wall [0.78, 0.72, 0.62, 1], roof [0.4, 0.35, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Curved porch approximated with angled deck segments; inset centering within merged outline.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: point-in outline wider than the squarish house leaves a large plinth slab; upper shingle story renders solid dark brown
footprintProblem: too-big
Pyramidal roof, small dormers, pedimented portico and curved/angled porch are present, but dormers are undersized, the two-tone frame treatment is exaggerated, and the over-wide footprint caps the verdict.
Fix round (stage-5): two-tone split properly -- upper shingle story now light wall material with thin roof-tone shingle bands (was solid near-black roof material); dormers enlarged (1.9x2.0 m); plinth quieted (0.12 m, inset, strictly inside outline). Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: point-in outline wider than the squarish house still leaves a large plinth slab in plan/iso
footprintProblem: too-big
Upper shingle story is now light with thin bands rather than solid dark brown, and dormers are enlarged, but the bands render as strong log-like striping, dormer windows remain tiny, the pedimented portico is token, and the curved porch reads as a straight flat porch. Windows are a tall narrow invented grid. The quieted plinth still covers the over-wide outline, capping footprint fit at 2.
