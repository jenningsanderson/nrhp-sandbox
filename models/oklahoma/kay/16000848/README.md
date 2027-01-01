---
nrhp_ref: '16000848'
name: Hatashita, Henry C., House
state: oklahoma
county: kay
city: Ponca City
address: 1408 Pioneer Rd.
gers_id: 6b526f3e-8b13-4148-acf1-ff84712eb1f2
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held: nearest score 23.7
  dist 16.3 area 380 elongated incl porch/garage/grounds; house modelled inside frame
  subset. NPS Text digitized (Photos placeholder; embedded photos viewed), Section
  7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled tile
  roof no overhang 1-story+basement rusticated stone front west gable 3x8-light casements
  arched attic vent portico stone column/wall scroll tops short arched paneled door
  large casements sloped stone chimney east rear shed porch stacked stone steps. Awaiting
  independent judge.'
lon: -97.06622532
lat: 36.71409262
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000848.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000848.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000848
sculpt: sculpt.py
anchor:
  lon: -97.06622532
  lat: 36.71409262
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005124a9963e4458c09b594b01695b4240f24c1e053e4458c01e520c90685b42401b9b1da93e4458c0b45fd273665b42402e0c47463d4458c0d869ff5e655b42400400c79e3d4458c01abbe93b645b424005d8eced3b4458c0cd23dae9625b4240d051fd393b4458c0437c163a655b4240cf4bc5c63c4458c0cca1a06f665b42403b6414153b4458c0e71835046c5b424087f8872d3d4458c00388cca66d5b42405124a9963e4458c09b594b01695b4240
  bbox:
  - -97.0663245
  - 36.7139561
  - -97.0661061
  - 36.7142838
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: identity_held: nearest
    score 23.7 dist 16.3 area 380 elongated incl porch/garage/grounds; house modelled
    inside frame subset. NPS Text digitized (Photos placeholder; embedded photos viewed),
    Section 7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled
    tile roof no overhang 1-story+basement rusticated stone front west gable 3x8-light
    casements arched attic vent portico stone column/wall scroll tops short arched
    paneled door large casements sloped stone chimney east rear shed porch stacked
    stone steps. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000848 — Hatashita, Henry C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photos viewed), Section 7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled tile roof no overhang 1-story+basement rusticated stone front west gable 3x8-light casements arched attic vent portico stone column/wall scroll tops short arched paneled door large casements sloped stone chimney east rear shed porch stacked stone steps.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `6b526f3e-8b13-4148-acf1-ff84712eb1f2` v4, score 23.7, dist 16.3 m,
area 379.6 m², sources ['Microsoft ML Buildings']. identity_held: nearest score 23.7 dist 16.3 area 380 elongated incl porch/garage/grounds; house modelled inside frame subset.
Anchor = footprint ring vertex-mean (-97.06622532, 36.71409262), never the NRHP point [-97.06638899999996, 36.71436100000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-10.95,18.71] v[-12.05,10.0] m on footprint axes
   (u at 63.9°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 4.6 m / total 7.6 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held: nearest score 23.7 dist 16.3 area 380 elongated incl porch/garage/grounds; house modelled inside frame subset. NPS Text digitized (Photos placeholder; embedded photos viewed), Section 7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled tile roof no overhang 1-s") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000848 Hatashita, Henry C., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: nearest score 23.7 dist 16.3 area 380 elongated incl porch/garage/grounds; house modelled inside frame subset. NPS Text digitized (Photos placeholder; embedded photos viewed), Section 7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled tile roof no overhang 1-s
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photos viewed), Section 7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled tile roof no overhang 1-story+basement rusticated stone front west gable 3x8-light casements arched attic vent portico stone column/wall scroll tops short arched paneled door large casements sloped stone chimney east rear shed porch stacked stone steps. Model: 1. Massing: footprint-rooted rect u[-10.95,18.71] v[-12.05,10.0] m on footprint axes (u at 63.9°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 23.7, dist 16.3 m, area 379.6 m², sources ['Microsoft ML Buildings']. identity_held: nearest score 23.7 dist 16.3 area 380 elongated incl porch/garage/grounds; house modelled inside frame subset. Anchor = footprint ring vertex-mean (-97.06622532, 36.71409262), never the NRHP point [-97.0663889 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: nearest score 23.7 dist 16.3 area 380 elongated incl porch/garage/grounds; house modelled inside frame subset. NPS Text digitized (Photos placeholder; embedded photos viewed), Section 7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled tile roof no overhang 1-s
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photos viewed), Section 7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled tile roof no overhang 1-story+basement rusticated stone front west gable 3x8-light casements arched attic vent portico stone column/wall scroll tops short arched paneled Stage-5 fix components: porch_gable, parapet, arch (evidence-supported: porch_gable, parapet, arch; unsupported/generic: none); triangles 346->394, bbox [23.9, 8.8, 30.8]->[25.8, 8.8, 33.9] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
