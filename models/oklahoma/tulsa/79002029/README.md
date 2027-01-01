---
nrhp_ref: '79002029'
name: Cosden Building
state: oklahoma
county: tulsa
city: Tulsa
address: 409 S. Boston
gers_id: 09826af7-5630-4978-ad4f-e3152fde26b6
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 90 point-in-footprint area 1610 but footprint
  is Mid-Continent Tower (height 156m) enclosing Cosden - merged/complex identity_held;
  15-story Cosden modelled, tower above not modelled. Awaiting independent judge.'
lon: -95.98895008
lat: 36.15268028
eave_height_m: 52
total_height_m: 56
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002029
sculpt: sculpt.py
anchor:
  lon: -95.98895008
  lat: 36.15268028
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a1d9756f45ff57c031067bb889134240c3bd8d2848ff57c073bc02d193134240a2a06f664fff57c0640795b88e13424032642b1e4dff57c01541f740861342404a1cc3ad4cff57c021510da084134240a1d9756f45ff57c031067bb889134240
  bbox:
  - -95.9892212
  - 36.1524849
  - -95.988613
  - 36.1529485
publishable: false
footprint_problem: merged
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
    noted, iteration continues; identity_held: score 90 point-in-footprint area 1610
    but footprint is Mid-Continent Tower (height 156m) enclosing Cosden - merged/complex
    identity_held; 15-story Cosden modelled, tower above not modelled. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002029 — Cosden Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Cosden Building 1918, fifteen-story reinforced concrete, Sullivanesque with Venetian Gothic terra-cotta skin, regular office window grid, ornate crown/cornice, ground-floor terra-cotta facade, skybridge in photo 2 (not modelled). Later Mid-Continent Tower built around/above it.

## Match decision

Chosen GERS `09826af7-5630-4978-ad4f-e3152fde26b6` v2, score 90.0, dist 0.0 m,
area 1609.9 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 1610 but footprint is Mid-Continent Tower (height 156m) enclosing Cosden - merged/complex identity_held; 15-story Cosden modelled, tower above not modelled.
Anchor = footprint ring vertex-mean (-95.98895008, 36.15268028), never the NRHP point [-95.98910699599998, 36.15275501900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-17.42,26.06] v[-16.07,21.11] m on footprint axes
   (u at 23.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 52 m / total 56 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: score 90 point-in-footprint area 1610 but footprint is Mid-Continent Tower (height 156m) enclosing Cosden - merged/complex identity_held; 15-story Cosden modelled, tower above not modelled.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002029 Cosden Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: score 90 point-in-footprint area 1610 but footprint is Mid-Continent Tower (height 156m) enclosing Cosden - merged/complex identity_held; 15-story Cosden modelled, tower above not modelled.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Cosden Building 1918, fifteen-story reinforced concrete, Sullivanesque with Venetian Gothic terra-cotta skin, regular office window grid, ornate crown/cornice, ground-floor terra-cotta facade, skybridge in photo 2 (not modelled). Later Mid-Continent Tower built around/above it. Model: 1. Massing: footprint-rooted rect u[-17.42,26.06] v[-16.07,21.11] m on footprint axes (u at 23.4°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 1609.9 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 1610 but footprint is Mid-Continent Tower (height 156m) enclosing Cosden - merged/complex identity_held; 15-story Cosden modelled, tower above not modelled. Anchor = footprint ring vertex-mean (-95.98 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: score 90 point-in-footprint area 1610 but footprint is Mid-Continent Tower (height 156m) enclosing Cosden - merged/complex identity_held; 15-story Cosden modelled, tower above not modelled.
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Cosden Building 1918, fifteen-story reinforced concrete, Sullivanesque with Venetian Gothic terra-cotta skin, regular office window grid, ornate crown/cornice, ground-floor terra-cotta facade, skybridge in photo 2 (not modelled). Later Mid-Continent Tower built around/above Stage-5 fix components: reveals (evidence-supported: reveals; unsupported/generic: none); triangles 5500->5506, bbox [54.9, 54.5, 51.6]->[54.9, 54.5, 51.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
