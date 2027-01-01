---
nrhp_ref: '78002272'
name: Hooper Brothers Coffee Company Building
state: oklahoma
county: tulsa
city: Tulsa
address: 731--733 E. Admiral Blvd.
gers_id: 18095103-30f2-492a-b95e-783c36132cbb
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: exact-name candidate dist 32.8m area 365 chosen
  over nearer 890m2 unnamed block (too large, likely merged neighbour); identity_held.
  Awaiting independent judge.'
lon: -95.98272443
lat: 36.15923693
eave_height_m: 8
total_height_m: 9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002272
sculpt: sculpt.py
anchor:
  lon: -95.98272443
  lat: 36.15923693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008aaf7614e7fe57c0791f4773641442408582ad6de5fe57c0d60c5f155e144240099b4bbbe2fe57c01de736e15e144240e48d8296e4fe57c02b4eb516661442408aaf7614e7fe57c0791f477364144240
  bbox:
  - -95.982854
  - 36.1591212
  - -95.9825886
  - 36.1593655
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
    noted, iteration continues; identity_held: exact-name candidate dist 32.8m area
    365 chosen over nearer 890m2 unnamed block (too large, likely merged neighbour);
    identity_held. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002272 — Hooper Brothers Coffee Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Hooper Brothers Coffee Co. 1920s two-story red brick commercial/industrial, relieved arch windows north elevation, brick sign HOOPER BROS. COFFEE CO. on front parapet (lettering not modelled), loading dock foundation, regular segmental-arch sash, flat roof; photos south/west + west wall sign.

## Match decision

Chosen GERS `18095103-30f2-492a-b95e-783c36132cbb` v1, score 32.2, dist 32.8 m,
area 365.4 m², sources ['OpenStreetMap']. exact-name candidate dist 32.8m area 365 chosen over nearer 890m2 unnamed block (too large, likely merged neighbour); identity_held.
Anchor = footprint ring vertex-mean (-95.98272443, 36.15923693), never the NRHP point [-95.98224059799998, 36.15923494100008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.51,14.04] v[-7.39,7.36] m on footprint axes
   (u at -67.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 8 m / total 9 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: exact-name candidate dist 32.8m area 365 chosen over nearer 890m2 unnamed block (too large, likely merged neighbour); identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002272 Hooper Brothers Coffee Company Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: exact-name candidate dist 32.8m area 365 chosen over nearer 890m2 unnamed block (too large, likely merged neighbour); identity_held.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Hooper Brothers Coffee Co. 1920s two-story red brick commercial/industrial, relieved arch windows north elevation, brick sign HOOPER BROS. COFFEE CO. on front parapet (lettering not modelled), loading dock foundation, regular segmental-arch sash, flat roof; photos south/west + west wall sign. Model: 1. Massing: footprint-rooted rect u[-12.51,14.04] v[-7.39,7.36] m on footprint axes (u at -67.3°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 32.2, dist 32.8 m, area 365.4 m², sources ['OpenStreetMap']. exact-name candidate dist 32.8m area 365 chosen over nearer 890m2 unnamed block (too large, likely merged neighbour); identity_held. Anchor = footprint ring vertex-mean (-95.98272443, 36.15923693), never the NRHP point [-95.982240597 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: exact-name candidate dist 32.8m area 365 chosen over nearer 890m2 unnamed block (too large, likely merged neighbour); identity_held.
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Hooper Brothers Coffee Co. 1920s two-story red brick commercial/industrial, relieved arch windows north elevation, brick sign HOOPER BROS. COFFEE CO. on front parapet (lettering not modelled), loading dock foundation, regular segmental-arch sash, flat roof; photos south/west + west wall Stage-5 fix components: service, parapet, sign, reveals (evidence-supported: service, parapet, sign, reveals; unsupported/generic: none); triangles 884->930, bbox [25.0, 9.4, 30.7]->[25.0, 9.4, 30.7] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
