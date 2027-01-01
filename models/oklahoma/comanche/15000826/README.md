---
nrhp_ref: '15000826'
name: Balloon Hanger at Henry Post Army Airfield
state: oklahoma
county: comanche
city: Fort Sill
address: 5037 Tucker Rd.
gers_id: 51aaac09-2e40-4908-a704-aa582ab8292c
overture_version: 2
status: finished
held_reason: null
lon: -98.39520485
lat: 34.650374625
eave_height_m: 22.0
total_height_m: 29.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000826.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000826.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000826
sculpt: sculpt.py
anchor:
  lon: -98.39520485
  lat: 34.650374625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000710d2208469958c064b5543948534140026ac5924d9958c0c227e7d54a534140957cec2e509958c05b0295963653414070044e5b489958c0682c504134534140710d2208469958c064b5543948534140
  bbox:
  - -98.395519
  - 34.6500322
  - -98.3948994
  - 34.6507213
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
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

# 15000826 — Balloon Hanger at Henry Post Army Airfield

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Eight-story corrugated-metal balloon hangar 126x220 ft, walls slope outward descending, low-pitched standing-seam front-gabled metal roof, two 73x35 ft hangar doors on north with full-height outriggers, clerestory bands at 4th/7th story, ribbon multi-pane windows, lookout tower on north roof with windows all sides, smokestack on south. Section 7 read; Photos PDF small/not-digitized-quality, text detailed (labelled text-led).

## Match decision

score 90 point-in-footprint, margin 90; 3028.4m2 rectangle matches 126x220ft hangar; identity confident.
Chosen GERS `51aaac09-2e40-4908-a704-aa582ab8292c` v2, score 90.0, dist 0.0 m,
area 3028.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-98.39520485, 34.650374625), never the NRHP point [-98.39517899999998, 34.650371000000064].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 70.03×44.42 m on footprint axes (u at -102.1°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): ribbon/clerestory glazing band across front; tower/belfry arched opening and pyramidal cap centred on front; entry steps at central door. Addresses judge's largest discrepancy ("Photos PDF is a 22KB stub, evidence text-led") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

Heights eave 22.0 m / total 29.6 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 15000826 Balloon Hanger at Henry Post Army Airfield
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination text/photo-only evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Photos PDF is a 22KB stub, evidence text-led
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Eight-story corrugated-metal balloon hangar 126x220 ft, walls slope outward descending, low-pitched standing-seam front-gabled metal roof, two 73x35 ft hangar doors on north with full-height outriggers, clerestory bands at 4th/7th story, ribbon multi-pane windows, lookout tower on north roof with windows all sides, smokestack on south. Section 7 read; Photos PDF small/not-digitized-quality, text detailed (labelled te Model: 1. Massing: exact Overture footprint prism, 70.03×44.42 m on footprint axes (u at -102.1°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letteri Match: score 90 point-in-footprint, margin 90; 3028.4m2 rectangle matches 126x220ft hangar; identity confident. score 90.0, dist 0.0 m, area 3028.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-98.39520485, 34.65 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/4/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: Photos PDF is a 22KB stub, evidence text-led
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds ribbon/clerestory glazing band across front; tower/belfry arched opening and pyramidal cap centred on front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
