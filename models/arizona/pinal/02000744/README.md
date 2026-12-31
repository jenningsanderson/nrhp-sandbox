---
nrhp_ref: '02000744'
name: House at 323 West Eighth St.
state: arizona
county: pinal
city: Casa Grande
address: 323 W. Eighth St.
gers_id: 3edc9cf2-32ba-4345-b040-5dca9bbfc424
overture_version: 2
status: held
held_reason: 'identity_held: assumptive nearest <=25m'
lon: -111.75708142
lat: 32.880283
eave_height_m: 3.3
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000744.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000744.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000744
sculpt: sculpt.py
anchor:
  lon: -111.75708142
  lat: 32.880283
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a76f3e1a73f05bc0005d8f1daf7040408f9a650575f05bc0d0aae001af7040409aa443f174f05bc08bdc781cab704040e919b10573f05bc0ba8e2738ab704040a76f3e1a73f05bc0005d8f1daf704040
  bbox:
  - -111.7571424
  - 32.8802219
  - -111.7570204
  - 32.8803441
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: assumptive nearest <=25m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000744 — House at 323 West Eighth St.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Bungalow/Craftsman wood-frame house, wood shingle walls with weatherboard lower 3ft, wood shingle roof, side-gabled main roof with gabled entry-porch wing protruding from front, battered porch piers, exterior chimney, decorative porch-gable treatment, L-plan porch filling rectangle. Photo: shingled gable front, stone/battered porch piers, steep roof. Front modelled on long -v face per photo form; street orientation inference flagged.

## Match decision

Chosen GERS `3edc9cf2-32ba-4345-b040-5dca9bbfc424` v2, score 32.5, dist 7.5 m,
area 144.1 m², sources OpenStreetMap, Microsoft ML Buildings.
score 32.5, dist 7.5m, area 144.1m2 vs <1500sqft; margin 7.7 over 48m2 outbuilding-scale candidate. Porch zone within footprint front strip, main wall recessed.
Next candidate: 2f1b2569-c575-47ed-a737-6e5845abc716 score 24.8 dist 15.2 m area 48.4 m².
Identity: identity_held: assumptive nearest <=25m; front-face orientation inferred.
Anchor = footprint ring vertex-mean (-111.75708142, 32.880283), never the NRHP point [-111.75721944299994, 32.88026711100002].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at -88.0°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

Palette WALL [0.55, 0.44, 0.32] texture clapboard, ROOF [0.42, 0.34, 0.26], ACCENT [0.16, 0.14, 0.12]
— chosen to read as the documented material, not generic tan.
Heights eave 3.3 m / total 5.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000744 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: tapered fieldstone chimney and stone porch-pier bases are modelled in brown wall material, so the stone identity does not read; entry door is on the front wall rather than the side of the projecting wing
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Wood-shingle Bungalow/Craftsman house <1500 sq ft: side-gabled main roof, gabled entry-porch wing protruding from front, battered piers, exterior chimney, porch-gable vent, weatherboard lower 3 ft, 1/1-4/1 double-hung windows. Model captures side gable + porch gable, piers/columns, lower band, brackets, vent and chimney. Footprint 144 m2, assumptive 7.5 m, front orientation inferred and flagged. Palette brown shingle/clapboard and brown shingle roof checked in sculpt.py against tan render; rear shed addition not modelled.

## Regression / detail check
Stage-3 porch/chimney/brackets evidence-based; windows regular. Detail: chimney present but not tapered stone; no signage/dormer invented.
