---
nrhp_ref: '02000743'
name: House at 222 West Ninth St.
state: arizona
county: pinal
city: Casa Grande
address: 222 W. Ninth St.
gers_id: 905af4e0-cfb4-4e40-9684-a684e1e10830
overture_version: 1
status: held
held_reason: 'identity_held: assumptive nearest <=25m'
lon: -111.7558149
lat: 32.88187277
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000743
sculpt: sculpt.py
anchor:
  lon: -111.7558149
  lat: 32.88187277
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007c7c42765ef05bc0446b459be370404034b09f0f60f05bc02c29779fe3704040b12da81460f05bc01dd02dcfde704040f9f94a7b5ef05bc0a05225cade7040407c7c42765ef05bc0446b459be3704040
  bbox:
  - -111.7558643
  - 32.881799
  - -111.7557655
  - 32.8819465
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 02000743 — House at 222 West Ninth St.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Bungalow/Craftsman wood-frame stucco house, little over 1000sqft, front street-facing gable echoed by smaller porch gable, porch on concrete slab with tapered/battered piers and carved wood posts, 1/1 double-hung wood windows, entry slightly offset, eave brackets/rafter tails, decorative attic vents. Photo: wide front gable, inset porch, metal roof.

## Match decision

Chosen GERS `905af4e0-cfb4-4e40-9684-a684e1e10830` v1, score 32.0, dist 8.0 m,
area 148.2 m², sources OpenStreetMap, USGS Lidar.
score 32.0, dist 8.0m, area 148.2m2 incl porch; margin 14.7. Rectangle 16.2 deep x 9.2 wide on footprint axes; porch modelled within front 2.5m of footprint, main wall recessed behind it.
Next candidate: 03c0276a-49b2-468f-b90d-79a30a8cfc65 score 17.3 dist 22.7 m area 165.6 m².
Identity: identity_held: assumptive nearest <=25m.
Anchor = footprint ring vertex-mean (-111.7558149, 32.88187277), never the NRHP point [-111.75594973199998, 32.88180829400005].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at 89.6°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

Palette WALL [0.89, 0.84, 0.74] texture stucco, ROOF [0.55, 0.58, 0.56], ACCENT [0.16, 0.18, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 3.4 m / total 5.8 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000743 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: main and porch gables are steeper/taller (5.8 m total) than the low wide gables in the photo
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Bungalow/Craftsman stucco house, little over 1000 sq ft: front street-facing gable echoed by smaller porch gable, porch slab, tapered piers with carved posts, 1/1 double-hung windows, offset entry, brackets/rafter tails, attic vent. Model has both gables, piers+columns, slab, steps, brackets and a disc attic vent; front door/windows plausible. Footprint 148 m2 including porch, assumptive nearest at 8.0 m, identity_held but form converges. Palette stucco/grey metal roof in sculpt.py; renderer shows rear/side, porch at far edge.

## Regression / detail check
No regression; stage-3 porch/piers/brackets documented. Windows regular; vent is disc not decorative shape, no invented chimney/signage.
