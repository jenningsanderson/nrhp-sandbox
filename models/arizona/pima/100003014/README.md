---
nrhp_ref: '100003014'
name: Johnson, Donald S. and Elizabeth E., House
state: arizona
county: pima
city: Tucson
address: 5165 N Camino St.
gers_id: 261b6311-8401-4568-8bd5-4998fe772354
overture_version: 2
status: finished
held_reason: null
lon: -110.93331609
lat: 32.3003114
eave_height_m: 4.0
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003014
sculpt: sculpt.py
anchor:
  lon: -110.93331609
  lat: 32.3003114
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000db2a2dc8bbbb5bc001005bb97226404092866412bfbb5bc0896764eb74264040ebb424f6bfbb5bc0f6cda21c71264040c3860211bdbb5bc0f144b52d6f264040bdaf253fbdbb5bc0bca7bc676e264040e837a7edbabb5bc0516dcbdb6c26404065fd6662babb5bc0af8339306f2640407e2e64bfb8bb5bc0154fe2186e2640401ffbb4e5b7bb5bc0967db2bd7126404030d63730b9bb5bc07e4f519a722640408375d2b1b9bb5bc09de4fd6e7026404059abd106bbbb5bc02bb35252712640406b16c330bbbb5bc0554ca59f70264040e7be4120bcbb5bc0613cde3f71264040db2a2dc8bbbb5bc001005bb972264040
  bbox:
  - -110.9335914
  - 32.3001971
  - -110.9330992
  - 32.3004431
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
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

# 100003014 — Johnson, Donald S. and Elizabeth E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1931 Joesler Spanish Revival one-story stuccoed mud-adobe, elongated U-plan NW-SE, low-pitched exposed-beam gabled red barrel mission-tile roofs + flat parapet former garage, steel casements, enclosed Arizona Room porch NE centre flanked by front gables, decorative buttresses, protruding vigas, sculptural chimneys, hand-carved doors. Section 7 read; Photos stub, text-only.

## Match decision

Chosen GERS `261b6311-8401-4568-8bd5-4998fe772354` v2, score 90.0, dist 0.0 m,
area 553.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, area 553.4m2, no near rival; U masses shrunk centred.
Second candidate: score 0.0, dist 351.5 m, area 36.3 m², GERS 83703512-0974-49d1-a0c0-4b2e68f96741.
Anchor = footprint ring vertex-mean (-110.93331609, 32.30031140), never the NRHP point
(-110.93345, 32.30030000000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -10°, modelled 38×19 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

Palette WALL [0.92, 0.86, 0.74, 1], ROOF [0.62, 0.32, 0.2, 1], ACCENT [0.13, 0.17, 0.19, 1], texture stucco — from documented
materials in Evidence. Heights eave 4.0 m / total 6.0 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100003014 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3.5/4/4 = 3.50
Verdict: PASS
Largest discrepancy: elongated U-plan only weakly legible; modelled masses read as near-linear gabled range
footprintProblem: none

Critique: Low-pitch red mission-tile gables, flat parapet former garage, enclosed Arizona Room, buttresses, vigas, sculptural chimneys and stucco palette match Section 7; openings regular steel-casement rhythm. Point-in-footprint 553.4 m2, no rival. Chimneys reach 6.9 m vs stated total 6.0 m.

Regression/detail check: No dormers/signage invented; windows regular. Chimney height exceeds README total - fix metadata or chimney in a later round, not a silhouette invention.
