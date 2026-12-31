---
nrhp_ref: 76000131
name: Gilman Garrison House
state: new-hampshire
county: rockingham
city: Exeter
address: 12 Water St.
gers_id: 198109f6-a7e2-4cb8-8cbc-f7de4ae26263
overture_version: 2
status: finished
lon: -70.944727305
lat: 42.98068929
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000131
sculpt: sculpt.py
anchor:
  lon: -70.944727305
  lat: 42.98068929
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000d02dcfde74bc51c02870a1e1837d4540a7c8c62874bc51c039036dbc857d4540ac263e2d75bc51c07ad85592867d45400053ab5475bc51c026080db3867d45400ba2a47675bc51c056babbce867d4540bebca54176bc51c008a7aa75877d45406a4b1de475bc51c0376dc669887d45401ddf837c75bc51c00126ba78897d4540e20bee6275bc51c0ef44ffba897d4540c334c29176bc51c09b8823b48a7d4540f94784eb76bc51c066bd18ca897d454076dc950277bc51c031348ddc897d454028113c1977bc51c0906ad8ef897d45403aef5a9d77bc51c09cd61297887d45400a26a36f77bc51c073295371887d4540d451c4d878bc51c0217f1fc4847d4540dbb80f8a77bc51c06f08fab0837d4540abd84e4a77bc51c0f8753b56847d4540bde71b2c77bc51c08702113d847d4540e1c09ab976bc51c0806db367857d4540d02dcfde74bc51c02870a1e1837d4540
  bbox:
  - -70.9448759
  - 42.9805814
  - -70.9445898
  - 42.9807954
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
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

# 76000131 — Gilman Garrison House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Two-story T-shaped log garrison house: earliest rectangular garrison stem E-W medium gable parallel Water St, gabled east end on Clifford; north wing N-S gable with hipped north end, south wing same orientation, wings five bays together; 1-story 2-bay hip addition west of north wing, 2-story lean-to porch south wing rear; red clapboard (south garrison unpainted), asphalt roofs, granite/fieldstone foundation, four brick chimneys, 5-bay north garrison facade central paneled door, yellow surrounds/cornice. Photo: dark red, shutters, three chimneys visible.

## Match decision

confident: top 198109f6 named 'Gilman Garrison House' score61.6 dist3.4 area251.1, T footprint matches text.
Chosen GERS `198109f6-a7e2-4cb8-8cbc-f7de4ae26263` v2, score 61.6, dist 3.4 m, area 251.1 m².
Identity: confident.
Anchor = footprint ring vertex-mean (-70.944727305, 42.980689290), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 61°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.
5. Fix round: chimneys recoloured brick (dark-red wall material; yellow accent kept for surrounds/cornice), north wing given hipped end, 1-story 2-bay hip addition west of north wing, open 2-story lean-to porch on south-wing rear (outside footprint, as documented), dark shutters both floors. Awaiting re-judge; held.

Heights eave 6.2 m / total 9.0 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 76000131 Gilman Garrison House
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Chimneys are yellow (accent colour) instead of brick; recolour chimneys brick, add 1-story hip addition and lean-to porch, hip the north wing end
footprintProblem: none
T-shaped plan, dark-red clapboard, 5-bay garrison front with centre door and four chimneys in roughly right places match the named footprint.
Silhouette detail fails: all four brick chimneys render yellow because accent (yellow surrounds/cornice) was used as chimney material.
North wing's hipped end is modelled as a plain gable; documented 1-story 2-bay hip addition and 2-story lean-to porch are missing; shutters absent.
Footprint fit itself is good; held on features/materials, not identity.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Openings remain plain (yellow surrounds dominate some elevations) and the lean-to porch sits outside the footprint
footprintProblem: none
All prior defects addressed: chimneys are brick (dark-red wall material, yellow kept for surrounds/cornice), north wing end is hipped, 1-storey 2-bay hip addition and open 2-storey lean-to porch are modelled, dark shutters added.
No regression vs stage 3 — added complexity is documented; improvement 3.00→3.80.
T-plan footprint fit remains good (4); porch outside footprint is as documented, not a mismatch.
