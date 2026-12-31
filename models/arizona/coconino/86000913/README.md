---
nrhp_ref: '86000913'
name: House at 310 South Beaver
state: arizona
county: coconino
city: Flagstaff
address: 310 S. Beaver
gers_id: 1824c693-0cf2-404a-9ab3-871f2db9d1fe
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.6517307
lat: 35.19374177
eave_height_m: 3.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000913
sculpt: sculpt.py
anchor:
  lon: -111.6517307
  lat: 35.19374177
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d92c4d00b4e95bc044cf1c48cd984140434761cdb7e95bc0d76e168acf9841400788388cb8e95bc0d3197332cc98414050b637aeb5e95bc0ec33677dca98414091048651b5e95bc04a647a1dcc984140dfbb7262b4e95bc0742bdf8ecb984140d92c4d00b4e95bc044cf1c48cd984140
  bbox:
  - -111.6518889
  - 35.1936795
  - -111.6516114
  - 35.1938336
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000913 — House at 310 South Beaver

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (photos-only (inventory form), text not digitized)

Text not digitized; Photos PDF inventory form+photo viewed: 1910-16 1-story Craftsman bungalow, uncoursed malpais rubble stone, 30x30 ft nominal, gable roof wood shingles, exposed rafters, sweeping roof form, offset/recessed porch with truncated massive stone piers, 1/1 double-hung + wood casement, wood-shingle ornament, stone chimney, contributing garage similar design.

## Match decision

Chosen GERS `1824c693-0cf2-404a-9ab3-871f2db9d1fe` v2, score 39.7, dist 0.3 m,
area 237.5 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name None.
Point 0.3 m from footprint, score 39.7, but area 237.5 m2 vs nominal 30x30 ft (84 m2): footprint likely merges house+garage/additions. Margin only 3.2 over 48.8 m2 neighbour (possible garage). Sculpted footprint-rooted L mass, flagged too-big/merged.
Identity: identity_held: footprint too-big/merged vs nominal dimensions.
Anchor = footprint ring vertex-mean (-111.65173070, 35.19374177), never the NRHP point
(-111.65164756599995, 35.19371280900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 160.16°,
   u -9.3..13.2 m, v -6.1..6.0 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): shrunk 17 m merged block to documented 30x30 ft (9.1x9.1 m) bungalow centred in merged footprint, porch deck/piers inside footprint edge, remainder as low separated contributing garage; regular openings vs stage-3.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.23, 0.2, 0.19, 1] / roof [0.32, 0.26, 0.2, 1] / accent [0.45, 0.3, 0.18, 1], texture stone —
from evidence materials, not generic tan. Heights eave 3.2 m / total
6.0 m. Eave 3.2/total 6.0 m steep sweeping bungalow roof from photo; Overture 5.23 m plausible ridge check.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 86000913 House at 310 South Beaver

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 2/3/3.5/4/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint/model far too big: 237.5 m2 merged footprint modelled as a 17 m main block versus the documented 30x30 ft (84 m2) bungalow
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Photos-only inventory evidence: compact 1-story Craftsman bungalow in uncoursed malpais rubble stone, sweeping gable roof, exposed rafters, offset recessed porch on truncated massive stone piers, stone chimney, contributing garage. Stone palette, porch piers, rafter brackets and chimney are recognisable, but the merged house+garage/addition footprint is built out at full height, so massing and scale are wrong despite correct ingredients. Porch also projects beyond the footprint.

Regression/detail: openings regular; porch piers/chimney correct in kind but dwarfed by oversized roof mass. Footprint is the defect, not detailing.

## Re-judge after stage-5 fix - 86000913

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 3.5/3/3.5/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged 237.5 m2 footprint allocation is inferred: documented 30x30 ft bungalow centred with remainder as low garage, but house/garage split within the merged outline is unproven
footprintProblem: merged

Stage-5 fixes the stage-3 scale error: the 17 m full-height block is replaced by the documented 9.1x9.1 m bungalow with sweeping gable roof, exposed-rafter brackets, recessed porch on massive stone piers inside the footprint edge, stone chimney, and a low separated contributing garage. Uncoursed malpais rubble stone palette/texture in README matches the inventory form (renderer texture-blind). Porch piers render somewhat triangular and openings on unseen sides are inferred.

Regression/detail: openings regular vs stage-3, no irregular complexity added; chimney and truncated piers correct in kind, no dormers/signage invented. Footprint fit capped below 3 because the merged outline itself remains the defect.
