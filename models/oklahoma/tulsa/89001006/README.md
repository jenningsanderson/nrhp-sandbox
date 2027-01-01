---
nrhp_ref: '89001006'
name: Veasey, James Alexander, House
state: oklahoma
county: tulsa
city: Tulsa
address: 1802 S. Cheyenne Ave.
gers_id: eda4a102-a3ac-478c-b09e-67a0638e7d5a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: chosen dist 17.2m area 221 house-scale over
  nearer 98m2 narrow fragment (garage/wing); identity_held. Awaiting independent judge.'
lon: -95.99011001
lat: 36.1367878
eave_height_m: 7.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001006
sculpt: sculpt.py
anchor:
  lon: -95.99011001
  lat: 36.1367878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001cfba3b95fff57c034a891f1831142408e57c5c05fff57c059a48977801142402fb1e88c5eff57c0b2a7d370801142409af1118c5eff57c041bedfc3801142402409675c5dff57c02f8100be80114240ee68d25c5dff57c0a16af46a801142401273ff475cff57c08f2d156580114240a116de405cff57c069311ddf83114240b8c83d5d5dff57c07b6efce483114240ee68d25c5dff57c081cf0f238411424082983a7e5eff57c0930cef28841142404df8a57e5eff57c08dabdbea831142401cfba3b95fff57c034a891f183114240
  bbox:
  - -95.9902193
  - 36.1367308
  - -95.9900057
  - 36.1368457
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
    noted, iteration continues; identity_held: chosen dist 17.2m area 221 house-scale
    over nearer 98m2 narrow fragment (garage/wing); identity_held. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001006 — Veasey, James Alexander, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

James Alexander Veasey House: two-story Colonial Revival wood house imitating masonry, T-plan end gables, narrow bevelled dropsiding painted white, green shutters, pedimented recessed Adams entrance with engaged Tuscan columns + sidelights/fanlight, central front dormer, porte cochere one end, masonry chimney other end, dentil/modillion cornice; photo north elevation.

## Match decision

Chosen GERS `eda4a102-a3ac-478c-b09e-67a0638e7d5a` v2, score 22.8, dist 17.2 m,
area 221.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. chosen dist 17.2m area 221 house-scale over nearer 98m2 narrow fragment (garage/wing); identity_held.
Anchor = footprint ring vertex-mean (-95.99011001, 36.13678780), never the NRHP point [-95.98989605999998, 36.13696422900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-6.19,6.37] v[-9.31,9.75] m on footprint axes
   (u at 89.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.5 m / total 10.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): cornice/parapet cap band with dentil/bracket course; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: chosen dist 17.2m area 221 house-scale over nearer 98m2 narrow fragment (garage/wing); identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 89001006 Veasey, James Alexander, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: chosen dist 17.2m area 221 house-scale over nearer 98m2 narrow fragment (garage/wing); identity_held.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: James Alexander Veasey House: two-story Colonial Revival wood house imitating masonry, T-plan end gables, narrow bevelled dropsiding painted white, green shutters, pedimented recessed Adams entrance with engaged Tuscan columns + sidelights/fanlight, central front dormer, porte cochere one end, masonry chimney other end, dentil/modillion cornice; photo north elevation. Model: 1. Massing: footprint-rooted rect u[-6.19,6.37] v[-9.31,9.75] m on footprint axes (u at 89.3°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 22.8, dist 17.2 m, area 221.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. chosen dist 17.2m area 221 house-scale over nearer 98m2 narrow fragment (garage/wing); identity_held. Anchor = footprint ring vertex-mean (-95.99011001, 36.13678780), never the NRHP point [-95.98989605999998 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: chosen dist 17.2m area 221 house-scale over nearer 98m2 narrow fragment (garage/wing); identity_held.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: James Alexander Veasey House: two-story Colonial Revival wood house imitating masonry, T-plan end gables, narrow bevelled dropsiding painted white, green shutters, pedimented recessed Adams entrance with engaged Tuscan columns + sidelights/fanlight, central front dormer, porte cochere one end, masonry chimney other Stage-5 fix components: cornice_dentil, dormer (evidence-supported: cornice_dentil, dormer; unsupported/generic: none); triangles 512->638, bbox [19.6, 10.8, 12.5]->[19.6, 10.8, 12.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
