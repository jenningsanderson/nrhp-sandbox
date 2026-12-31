---
nrhp_ref: '77000465'
name: Cornwall, Mason, House
state: idaho
county: latah
city: Moscow
address: 308 S. Hayes St.
gers_id: e17c4c0c-fdda-4e67-8512-b39110346285
overture_version: 2
status: finished
held_reason: null
lon: -116.9880721875
lat: 46.7321337625
eave_height_m: 6.8
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000465
sculpt: sculpt.py
anchor:
  lon: -116.9880721875
  lat: 46.7321337625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004197152f3b3f5dc0efb897eab85d47402e4ec6423e3f5dc00d0055dcb85d474051b17b3c3e3f5dc0850e153eb65d474010806e1e3d3f5dc0028c1d43b65d474087e17e1b3d3f5dc020634914b55d47405ead24c33b3f5dc032a0281ab55d4740538c3dc53b3f5dc07fad0100b65d47409a9a5f283b3f5dc03eec8502b65d47404197152f3b3f5dc0efb897eab85d4740
  bbox:
  - -116.9881751
  - 46.7320886
  - -116.9879857
  - 46.7322057
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000465 — Cornwall, Mason, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1889 high Victorian Italianate brick with smooth stucco veneer simulating cut stone, two-story L plan entry left of intersection, wing terminates in two-story bay, one-story shed extension rear, red tile hipped roof, gabled dormers left/rear, first-story round-arched openings linked by band molding, rusticated quoins, bracketed eaves, one-story portico replacing bracketed porch, cupola removed after 1940 (not modelled). Photo front from west.

## Match decision

Chosen L-shaped 154m2 footprint matches documented L plan; rejected rectangular 157m2 footprint S and 187m2 further S as neighbouring houses despite similar distance. Chosen e17c4c0c-fdda-4e67-8512-b39110346285 v2, score 30.1, dist 9.9 m,
area 154.4 m2. Anchor = footprint ring vertex-mean (-116.9880721875, 46.7321337625),
never the NRHP point (-116.98830285599996, 46.732116147000056).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 6.8 m / total 9.9 m from nomination form, documented
dimensions and photo proportion. Wall [0.84, 0.8, 0.72, 1], roof [0.58, 0.2, 0.14, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

Stage-5 fix (judge 3.40, largest discrepancy: two-story bay wing and quoins/bracketed eaves weak, portico flat slab, dormers tiny): two-story polygonal bay proud of west front with arched/sash windows, midpoint band and pyramidal cap; rusticated quoins as seated alternating blocks at five corners; bracket rows seated under eaves on all four faces; portico rebuilt with columns, entablature, hipped roof and steps; dormers enlarged (2.0m wide) on south/rear/west. Seated proud openings, round-arched first story linked by band molding; wall baseColorFactor over light ashlar texture; total height 9.9m (chimney). FOOTPRINTS/anchor unchanged, footprintProblem: none. Candidate = `rounds/stage-5.gltf`; held pending re-judge.

## Judge reviews

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Two-story bay wing and rusticated quoins/bracketed eaves weak; portico is a flat red slab, dormers tiny
footprintProblem: none

## Independent re-judge (stage-5 candidate)

Polygonal two-story bay, seated rusticated quoins, bracket rows, columned portico with hipped roof/steps and enlarged dormers are all visible; red tile roof and stucco palette match, rear shed remains plain but not blocking.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: none blocking
footprintProblem: none
