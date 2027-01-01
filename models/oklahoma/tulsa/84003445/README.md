---
nrhp_ref: '84003445'
name: Southwestern Bell Main Dial Building
state: oklahoma
county: tulsa
city: Tulsa
address: 424 Detroit Ave.
gers_id: 2583a3e1-92fb-4ca8-9c6b-898d1cae893e
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: point-in First Baptist mega-footprint rejected
  as merged/wrong; chosen unnamed dist 34.2m area 1004 east toward 424 Detroit Ave,
  size/form converge - identity_held. Awaiting independent judge.'
lon: -95.98693498
lat: 36.15282502
eave_height_m: 34
total_height_m: 38
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003445
sculpt: sculpt.py
anchor:
  lon: -95.98693498
  lat: 36.15282502
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000021bfc81528ff57c0cc1b711294134240061d63dd2eff57c0467820578f1342407235b22b2dff57c007a172028913424010d0d8f225ff57c0349d9d0c8e1342406f17f5a427ff57c073744b619413424021bfc81528ff57c0cc1b711294134240
  bbox:
  - -95.9872354
  - 36.1526187
  - -95.9866912
  - 36.1529657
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
    noted, iteration continues; identity_held: point-in First Baptist mega-footprint
    rejected as merged/wrong; chosen unnamed dist 34.2m area 1004 east toward 424
    Detroit Ave, size/form converge - identity_held. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003445 — Southwestern Bell Main Dial Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Southwestern Bell Main Dial Building: light brown brick Art Deco, first-floor large arched windows in terra-cotta frames, terra-cotta quoins/ornament/pinnacles, vertical piers, setback crown; photo facing NW shows ~10-story tower over 2-story base (1924 base framed for 7 more).

## Match decision

Chosen GERS `2583a3e1-92fb-4ca8-9c6b-898d1cae893e` v3, score 5.8, dist 34.2 m,
area 1004.1 m², sources ['OpenStreetMap']. point-in First Baptist mega-footprint rejected as merged/wrong; chosen unnamed dist 34.2m area 1004 east toward 424 Detroit Ave, size/form converge - identity_held.
Anchor = footprint ring vertex-mean (-95.98693498, 36.15282502), never the NRHP point [-95.98755954999996, 36.15297394300006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-25.39,17.85] v[-13.98,9.32] m on footprint axes
   (u at 23.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 34 m / total 38 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: point-in First Baptist mega-footprint rejected as merged/wrong; chosen unnamed dist 34.2m area 1004 east toward 424 Detroit Ave, size/form converge - identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003445 Southwestern Bell Main Dial Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in First Baptist mega-footprint rejected as merged/wrong; chosen unnamed dist 34.2m area 1004 east toward 424 Detroit Ave, size/form converge - identity_held.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Southwestern Bell Main Dial Building: light brown brick Art Deco, first-floor large arched windows in terra-cotta frames, terra-cotta quoins/ornament/pinnacles, vertical piers, setback crown; photo facing NW shows ~10-story tower over 2-story base (1924 base framed for 7 more). Model: 1. Massing: footprint-rooted rect u[-25.39,17.85] v[-13.98,9.32] m on footprint axes (u at 23.2°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 5.8, dist 34.2 m, area 1004.1 m², sources ['OpenStreetMap']. point-in First Baptist mega-footprint rejected as merged/wrong; chosen unnamed dist 34.2m area 1004 east toward 424 Detroit Ave, size/form converge - identity_held. Anchor = footprint ring vertex-mean (-95.98693498, 36.15282502), nev Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in First Baptist mega-footprint rejected as merged/wrong; chosen unnamed dist 34.2m area 1004 east toward 424 Detroit Ave, size/form converge - identity_held.
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Southwestern Bell Main Dial Building: light brown brick Art Deco, first-floor large arched windows in terra-cotta frames, terra-cotta quoins/ornament/pinnacles, vertical piers, setback crown; photo facing NW shows ~10-story tower over 2-story base (1924 base framed for 7 Stage-5 fix components: arches, pilaster, reveals (evidence-supported: arches, pilaster, reveals; unsupported/generic: none); triangles 2180->2266, bbox [49.1, 37.5, 38.6]->[49.1, 37.5, 38.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
