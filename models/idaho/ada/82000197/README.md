---
nrhp_ref: '82000197'
name: Eichelberger Apartments
state: idaho
county: ada
city: Boise
address: 612-24 N. 9th St.
gers_id: c95ca852-bb45-48e5-b677-dd38fd8df765
overture_version: 2
status: finished
held_reason: null
lon: -116.200307025
lat: 43.6204967375
eave_height_m: 7.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000197
sculpt: sculpt.py
anchor:
  lon: -116.200307025
  lat: 43.6204967375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002bfddf6cce0c5dc03206312b6fcf454083e04ca7d00c5dc031e6536c71cf4540dcaf4c09d20c5dc00fd4298f6ecf454054b8d4f7d00c5dc033de567a6dcf45406b984638d20c5dc0e7a8a3e36acf4540a0916346d30c5dc06fa01bf56bcf45404643c6a3d40c5dc04789022269cf4540415eb46cd20c5dc007e863e366cf45402bfddf6cce0c5dc03206312b6fcf4540
  bbox:
  - -116.2004785
  - 43.6203274
  - -116.2000992
  - 43.6206489
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000197 — Eichelberger Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story 111-by-45-foot brick and stucco apartments, colonial revival porticos keystones corner quoins strict symmetry, flattened U-shape with main entrance in recessed central section, stocky balconied porticos over main and secondary entrances in forward wings, two-story frame porches at rear, first story rosy brick with paler quoins and quoined keystoned surrounds, second story rough grey stucco, wide coffered frieze under modillion cornice, parapeted roofline, tall random-coursed stone foundations (photos from north and detail from southwest)"

## Match decision

Nearest outline U-plan 13.4x34.3 m converging with documented 45x111 ft (13.7x33.8 m) flattened U; rectangular neighbouring outlines rejected as they lack the recessed centre.
Chosen GERS c95ca852-bb45-48e5-b677-dd38fd8df765 v2 score 31.0 dist 9.0 m
area 386.5 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.200307025, 43.6204967375), never the NRHP point
(-116.20006266399997, 43.62066069300005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 7.2 m / total 8.0 m from documented dimensions
where given and photo proportion. Wall [0.62, 0.38, 0.3, 1], roof [0.4, 0.37, 0.33, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Rear frame porches simplified; stucco upper carried by trim material (two-tone split).
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/2/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: stocky balconied porticos, quoins and keystoned surrounds are essentially absent; lower brick story reads as blank panels
footprintProblem: none
Flattened U plan and 111x45 ft dimensions converge and the brick/stucco split is present, but renders show sparse narrow upper windows, panelled lower walls without quoined openings, and no meaningful porticos at the recessed main or wing entrances shown in text and photos.
Fix round (stage-5): stocky balconied porticos rebuilt at main + wing entrances (deep projection, fat quoined piers, balcony slab with railing, steps); corner quoins and quoined keystoned window surrounds added, windows widened; tones split properly (upper grey stucco = wall material, lower rosy brick = roof-tone, trim no longer a wall substitute). Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: lower-story windows are mostly blank rosy panels and entrances hide behind solid portico piers
footprintProblem: none
Balconied porticos with railings, corner quoins, quoined surrounds, widened upper windows and the grey-stucco-over-rosy-brick split are now present, and the flattened U plan matches the documented 111x45 ft. Quoin stacks render as oversized horizontal bars, portico piers are solid striped blocks obscuring the entrances, rear lower walls are blank panels, and the roof reads as a cream slab. Mean falls just below the pass line; footprint fit itself is sound.

## Final re-judge (stage-6)
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: rear two-story frame porches are reduced to a long shed canopy and the main entrance lacks its compound arch and lunette
footprintProblem: none
Independent z-buffered textured render of candidate.gltf (byte-identical to rounds/stage-6.gltf) against the NPS text and north/southwest photos. Stage-6 fixes verified: balconied porticos at the recessed main and wing entrances are opened up on square posts with low walls, balcony slabs, railings and steps, entrances and dark lower-story glazing are now visible within quoined/keystoned surrounds, and the parapeted roof reads dark rather than as a cream slab. The flattened U plan, strict symmetry, corner quoins and grey-stucco-over-rosy-brick split remain coherent with no regression; plain narrow glazing and flat untextured brick/stucco cap openings and materials at 3.
