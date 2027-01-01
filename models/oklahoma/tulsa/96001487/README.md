---
nrhp_ref: '96001487'
name: 66 Motel
state: oklahoma
county: tulsa
city: Tulsa
address: 3660 Southwest Blvd.
gers_id: 3fe7eb8d-1a75-4fc5-9b9e-24e25816aac7
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 14.4m score 25.6 area 1242 Overture
  name Data Management Record Storage = reuse of motel footprint - identity_held,
  footprint includes wings/court. Awaiting independent judge.'
lon: -96.01324817
lat: 36.11046894
eave_height_m: 4.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001487.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001487.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001487
sculpt: sculpt.py
anchor:
  lon: -96.01324817
  lat: 36.11046894
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000d86322a5d90058c081542f641a0e42402e742502d50058c0fb9fb250210e42401a2bd615d80058c0ec6987bf260e4240af46d15ed80058c051a5c1c8260e42400e4f0a4ed80058c06851e971290e4240243db1f3db0058c09703988d290e4240d771570adc0058c0b56feeaf1e0e4240d86322a5d90058c081542f641a0e4240
  bbox:
  - -96.0134302
  - 36.1101804
  - -96.013001
  - 36.1106431
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 14.4m score 25.6 area 1242
    Overture name Data Management Record Storage = reuse of motel footprint - identity_held,
    footprint includes wings/court. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001487 — 66 Motel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

66 Motel: one-story stucco main building with stepped parapet + projecting offset front entry, motel wings (2 buildings), flat roofs, regular room doors/windows facing court/road; photo looking SE. Lower story below grade at rear not modelled.

## Match decision

Chosen GERS `3fe7eb8d-1a75-4fc5-9b9e-24e25816aac7` v2, score 25.6, dist 14.4 m,
area 1241.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 14.4m score 25.6 area 1242 Overture name Data Management Record Storage = reuse of motel footprint - identity_held, footprint includes wings/court.
Anchor = footprint ring vertex-mean (-96.01324817, 36.11046894), never the NRHP point [-96.01293419499996, 36.11052489900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-31.94,19.04] v[-22.34,16.14] m on footprint axes
   (u at 89.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 4.2 m / total 5.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: nearest 14.4m score 25.6 area 1242 Overture name Data Management Record Storage = reuse of motel footprint - identity_held, footprint includes wings/court.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 96001487 66 Motel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 14.4m score 25.6 area 1242 Overture name Data Management Record Storage = reuse of motel footprint - identity_held, footprint includes wings/court.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 66 Motel: one-story stucco main building with stepped parapet + projecting offset front entry, motel wings (2 buildings), flat roofs, regular room doors/windows facing court/road; photo looking SE. Lower story below grade at rear not modelled. Model: 1. Massing: footprint-rooted rect u[-31.94,19.04] v[-22.34,16.14] m on footprint axes (u at 89.2°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 25.6, dist 14.4 m, area 1241.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 14.4m score 25.6 area 1242 Overture name Data Management Record Storage = reuse of motel footprint - identity_held, footprint includes wings/court. Anchor = footprint ring vertex-mean (-96.01324817, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 14.4m score 25.6 area 1242 Overture name Data Management Record Storage = reuse of motel footprint - identity_held, footprint includes wings/court.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 66 Motel: one-story stucco main building with stepped parapet + projecting offset front entry, motel wings (2 buildings), flat roofs, regular room doors/windows facing court/road; photo looking SE. Lower story below grade at rear not Stage-5 fix components: parapet (evidence-supported: parapet; unsupported/generic: none); triangles 452->456, bbox [39.0, 5.5, 51.5]->[39.2, 5.5, 51.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
