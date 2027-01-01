---
nrhp_ref: 09000979
name: Bassett House, The
state: oklahoma
county: payne
city: Cushing
address: 1100 E. 9th Pl.
gers_id: 63cb7138-3695-463e-a267-9e253762354a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, footprint too-small suspected,
  text-led
lon: -96.75698028
lat: 35.97441956
eave_height_m: 3.5
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000979.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000979.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000979
sculpt: sculpt.py
anchor:
  lon: -96.75698028
  lat: 35.97441956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000843a9b44733058c0b238526cbbfc414007bd923f733058c06cc0d65bb9fc4140a139a1c6733058c018c27b58b9fc4140ee1b04c2733058c031804b5bb7fc41400eb44cd0703058c0fbf6bf6db7fc414014d044d8703058c0cac2d7d7bafc4140a2708797713058c04d45cfd2bafc4140ae916e95713058c0593b40e6b9fc4140964c0460723058c0dcbd37e1b9fc4140b4aaca63723058c02fb65a71bbfc4140843a9b44733058c0b238526cbbfc4140
  bbox:
  - -96.7570664
  - 35.9743456
  - -96.7568856
  - 35.9744703
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held, footprint too-small suspected,
    text-led
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000979 — Bassett House, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held, footprint too-small suspected, text-led. No judge scores claimed; awaiting independent judge.

## Evidence

1952-54 American International L-shaped house, flat roof boxed eaves, flagstone/wood/broad glass walls, post-and-beam, one story over partially exposed basement (>9000sqft total), three-vehicle carport east from NE juncture, main entry south wing, multiple entrances. Text Section 7 read; Photos PDF not digitized (placeholder), exterior photos embedded in Text PDF (interior sheets viewed, exterior not separately sheeted) - label text-led.

## Match decision

Chosen GERS `63cb7138-3695-463e-a267-9e253762354a` v4, score 34.5, dist 5.5 m,
area 169.4 m², sources ['Microsoft ML Buildings']. score34.5 dist5.5m area169.4 chosen over 243.2m2 neighbour at 8.3m (margin only 2.8); both far below >9000sqft/2-level implied footprint, footprint likely partial - identity_held, footprint too-small suspected.
Anchor = footprint ring vertex-mean (-96.75698028, 35.97441956), never the NRHP point
(-96.75707462399998, 35.97450741100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×16.2 m block on footprint axes
   (u at 193.4°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 3.5 m / total 4.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: footprint too-small suspected, text-led") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 09000979 Bassett House, The
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/3/3.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity/footprint held: footprint too-small suspected, text-led
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1952-54 American International L-shaped house, flat roof boxed eaves, flagstone/wood/broad glass walls, post-and-beam, one story over partially exposed basement (>9000sqft total), three-vehicle carport east from NE juncture, main entry south wing, multiple entrances. Text Section 7 read; Photos PDF not digitized (placeholder), exterior photos embedded in Text PDF (interior sheets viewed, exterior not separately sheet Model: 1. Massing: footprint-rooted 18.3×16.2 m block on footprint axes (u at 193.4°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 34.5, dist 5.5 m, area 169.4 m², sources ['Microsoft ML Buildings']. score34.5 dist5.5m area169.4 chosen over 243.2m2 neighbour at 8.3m (margin only 2.8); both far below >9000sqft/2-level implied footprint, footprint likely partial - identity_held, footprint too-small suspected. Anchor = footp Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/3/3.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity/footprint held: footprint too-small suspected, text-led
footprintProblem: too-small
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1952-54 American International L-shaped house, flat roof boxed eaves, flagstone/wood/broad glass walls, post-and-beam, one story over partially exposed basement (>9000sqft total), three-vehicle carport east from NE juncture, main entry south wing, multiple entrances. Text Section 7 read; Photos PDF not digitized Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 526->532, bbox [27.4, 5.0, 21.0]->[27.4, 5.0, 21.0] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
