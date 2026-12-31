---
nrhp_ref: '87001581'
name: Boundary County Courthouse
state: idaho
county: boundary
city: Bonners Ferry
address: Kootenai St.
gers_id: 9152b732-e8b7-4ecd-95f7-c5d0e38438e1
overture_version: 3
status: finished
held_reason: null
lon: -116.3138704
lat: 48.69586805
eave_height_m: 9.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001581
sculpt: sculpt.py
anchor:
  lon: -116.3138704
  lat: 48.69586805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000091bea48c13145dc05ba5aabf14594840db8827bb19145dc05b632bc313594840c9d81a5b19145dc0756feaa80f5948407f0e982c13145dc075b169a51059484091bea48c13145dc05ba5aabf14594840
  bbox:
  - -116.3140705
  - 48.6957904
  - -116.3136703
  - 48.6959457
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 87001581 — Boundary County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; front orientation inferred north long facade from photo/name footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

1940 Art Deco two-story concrete courthouse raised basement rectangular plan flat roof, front 5 bays centered entrance fluted concrete pilasters triple/double windows middle three bays outset, bas-relief panels logging/mining/farming between stories central bays fluted panels outer, concrete steps Art Deco lamps multi-pane light over entry. Photo 1 viewed from northwest.

## Match decision

Corrected rematch score57.4 dist7.6m name-sim1.00 'Boundary County Courthouse' area389.3m2 28.0x14.0m; sheriff/tire-store candidates rejected by name. Original matcher scored it 117m away (bug).
Chosen GERS `9152b732-e8b7-4ecd-95f7-c5d0e38438e1` v3, corrected score 57.4, dist 7.6 m,
area 389.3 m², sources OpenStreetMap, Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.313870400, 48.695868050), never the NRHP point
(-116.31369711899998, 48.696014656000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.0×14.0 m frame at 6.8°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.5 m / total 10.2 m from nomination form, stories and
photo proportion (Overture height 8.833489418029785). Palette/texture `stucco` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Front 5-bay composition rebuilt across full width: outer double windows, middle-three outset bays with triple windows, fluted pilasters at divisions, bas-relief panels (central) and fluted panels (outer) between stories, multi-pane entry light.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Judge reviews

# Judge review — 87001581 Boundary County Courthouse

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: Front 5-bay composition collapses: openings concentrated centrally with large blank ends, middle-three-bays outset and bas-relief/fluted panels missing
footprintProblem: none

Named footprint, name-sim 1.00, dist 7.6 m, identity certain; orientation/front placement is the failure, not identity. Flat-roof concrete block, pilasters, steps/lamp and centered entry intent present vs photo from northwest, but triple/double window sets merge into dark panels and Art Deco panel detail is absent.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Full-width 5-bay front restored: outer doubles, outset middle-three triples, fluted pilasters/panels, steps/lamps; rhythm regular, no regression beyond panel/light overlap.
Final scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: Bas-relief panel partly covers multi-pane entry light and relief motifs are abstract blocks, not logging/mining/farming scenes
footprintProblem: none
