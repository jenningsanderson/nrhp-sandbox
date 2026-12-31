---
nrhp_ref: '82000294'
name: Price, Joe, House
state: idaho
county: bear-lake
city: Paris
address: W. 1st, North
gers_id: d0873d0b-87b8-47e9-9f53-d98582886f9c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.40193575
lat: 42.22944325
eave_height_m: 3.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000294
sculpt: sculpt.py
anchor:
  lon: -111.40193575
  lat: 42.22944325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c405a051bad95bc0bc7669c3611d4540adc3d155bad95bc0e350bf0b5b1d45401f85eb51b8d95bc0e350bf0b5b1d45404e098849b8d95bc0ecfa05bb611d4540c405a051bad95bc0bc7669c3611d4540
  bbox:
  - -111.401998
  - 42.229341
  - -111.401873
  - 42.229546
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

# 82000294 — Price, Joe, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Joe Price house 1906 Queen Anne cottage: single-story shiplap horizontal asymmetrical, hipped core, long lower-pitched gabled ell forward left clipped corners beveled bay, shorter ell right, hip-roofed porch ell-shaped around projecting corner square posts, shed back porch right rear, web-mullioned attic fanlights, segmented upper window sections molded heads, perforated bay brackets drop finials, flared vergeboards, coffered door. Photo from southeast.

## Match decision

Chosen d0873d0b v2 score34.0 dist6.0m area230m2 10.3x22.8m; outline far deeper than cottage, house modelled inset south portion, north remainder demoted to plinth, hence too-big.
Anchor = footprint ring vertex-mean (-111.40193575, 42.22944325), never the NRHP point
(-111.40180777699999, 42.22932077400003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.8 m / total 5.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.7, 0.66, 0.58, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: North extent of outline unexplained (rear fabric/yard); fanlights plain dark arch, no web mullions.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000294

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: The footprint outline is far deeper than the cottage and the demoted north plinth occupies most of the plan, dominating aerial views.
footprintProblem: too-big

South facade has the hipped core, long gabled ell with fanlight and bracket row, and hip-roofed porch on square posts, in shiplap texture. The beveled bay window is an oversized black slab and side/rear elevations are largely blank. The 230 m2 outline versus the inset cottage is a too-big footprint, capping the verdict.

## Fix round (stage-5)

Demoted north plinth quiet ground-tone 0.35 m panelized slab instead of cream; beveled bay rebuilt as three framed sash; back porch in wall material; rear elevation sash added. Too-big footprint cap remains.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The footprint outline is far deeper than the cottage and the demoted north plinth still occupies most of the plan, dominating aerial views; too-big caps the verdict.
footprintProblem: too-big

Fix verified: north plinth is now quiet ground-tone 0.35 m panelized slab, beveled bay rebuilt as three framed sash, back porch in wall material and rear sash added. South facade (hipped core, long gabled ell with fanlight, hip-roofed porch on square posts, shiplap) matches the photo with no regression, but the 230 m2 outline versus the inset cottage remains a too-big footprint.
