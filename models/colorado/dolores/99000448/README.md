---
nrhp_ref: '99000448'
name: Dey Building
state: colorado
county: dolores
city: Rico
address: 3 N. Glasgow
gers_id: eb934fcc-6fef-4f17-a9aa-4124096f260b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.031814
lat: 37.692491000000004
eave_height_m: 7.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000448
sculpt: sculpt.py
anchor:
  lon: -108.031814
  lat: 37.692491000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d80b056c07025bc06a4c88b9a4d8424030bb270f0b025bc06a4c88b9a4d8424030bb270f0b025bc0d1798d5da2d84240d80b056c07025bc0d1798d5da2d84240d80b056c07025bc06a4c88b9a4d84240
  bbox:
  - -108.031925
  - 37.692455
  - -108.031703
  - 37.692527
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000448 — Dey Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint length short of nomination 82ft. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Two-story two-part commercial block, Romanesque Revival, 25x82ft rectangular plan, basement rear access; asphalt flat roof pitches slightly rear; rubble sandstone foundation/basement/north/west/south walls, east facade coursed rough-faced red sandstone; east parapet rises to central open gable carved 1892 flanked by gable shoulders/cornice projections; second floor two sets paired semicircular-arched windows radiating voussoirs 1/1; first floor recessed entry storefront angled windows (rebuilt).

## Match decision

Chosen GERS `eb934fcc-6fef-4f17-a9aa-4124096f260b` v2, score 24.3, dist 15.7 m,
area 156.6 m², sources OpenStreetMap, Microsoft ML Buildings. nearest score24.3 dist15.7m area157m2 19.6x8.0m; width matches 25ft, length short of 82ft (25m) so footprint truncated/partial; 959m2 candidate south rejected merged. Assumptive <=25m, flagged.
Anchor = footprint ring vertex-mean (-108.031814, 37.692491000000004), never the NRHP point
(-108.03209292999998, 37.692574179000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.6×19.0 m block on footprint axes (u at 90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 7.6 m / total 8.8 m from nomination form and photo proportion.
Wall [0.55, 0.3, 0.24, 1] roof [0.32, 0.3, 0.29, 1] accent [0.8, 0.7, 0.58, 1] texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 99000448 Dey Building (dolores, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2/2/3.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Front central open gable/parapet with shoulders, four paired semicircular-arched second-floor windows and recessed storefront are not legible; model reads as a plain long shed/flat block.
footprintProblem: too-small

Footprint 19.6m long vs 82ft/25m text (width matches), so too-small/truncated. Red sandstone palette plausible. Fix front facade composition and storefront.
