---
nrhp_ref: '79000639'
name: Woodward Houses
state: delaware
county: new_castle
city: Wilmington
address: 701--703 West St.
gers_id: a7deeaf8-33b9-42dc-b2e2-cd2a55808522
overture_version: 3
status: finished
lon: -75.55284148888889
lat: 39.744202411111104
eave_height_m: 9.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000639
anchor:
  lon: -75.55284148888889
  lat: 39.744202411111104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000056f0db1063e352c0cc78003043df4340080bdddb63e352c0f1e489d640df43404677b58160e352c0873a072a3edf4340b172c34a60e352c04b5068fe3ddf43403b45fde45ee352c0c0fe902342df434069eed75361e352c0ef062c1444df43407b59c97d61e352c07804dc9843df4340273e2df562e352c0062f55c444df4340a3456c6663e352c078d6c97443df434056f0db1063e352c0cc78003043df4340
  bbox:
  - -75.5529699
  - 39.7440794
  - -75.5526669
  - 39.7442861
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000639 — Woodward Houses

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` (massing / openings / materials);
stage-3 = candidate (byte-identical copy), status held pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Match decision

Identity confidence: confident — exact Overture name 'Woodward Houses', 9.0 m, footprint contains both attached houses. Chosen GERS a7deeaf8-33b9-42dc-b2e2-cd2a55808522 v3,
score 56.0, dist 9.0 m, area 332.0 m2,
Overture height 5.035643577575684, name 'Woodward Houses', evidence ['dist 9.0m', "name-sim 1.00 'Woodward Houses'"].
NRHP point [-75.55263356999995, 39.74428441200007] (never the anchor). Anchor = footprint ring
vertex-mean (-75.55284148888889, 39.744202411111104), unverified.

## Evidence

Sec.7: "The [3.5]-story house at 701 is built entirely of quarried granite. A gable roof with two gable-roofed dormers and a box cornice... Double-hung windows, 9-over-9 on the first floor and 6-over-6 on the second and third floor, make up the 3-bay facade." "703 is 3 feet shorter in both length and width than 701. The main section of the house at 703 is built of stone, faced with pebble-dash stucco; the rear ell is built of brick. A gable roof with one gable-roofed dormer... facade of 703 is 3-bays wide"; Photo 1 exterior, Photo 3 door.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys/dormers/portico features as documented; lettering not modelled.

Form modelled: Both houses: 701 granite (taller, 2 dormers, 9/9+6/6) and 703 pebble-dash stucco (3 ft lower, 1 dormer, 6/6), each 3-bay facade with side-hall door, classical frontispiece, entrance stairs, shutters, box cornices, rear ells (east ell deeper per footprint), end/party chimneys.
Heights: eave 9.2 m, total 12.4 m (see sculpt.py
height note). Rendered with pipeline/render_gltf_png.py and viewed;
dormer/cross-gable placement fixed after render check, stage-3 re-saved
= candidate.

## Uncertainties

701/703 split line inferred (near-equal widths; footprint east block deeper, contradicting '703 shorter' in depth — rear ell geometry may include later additions). Which side is 701 taken from Photo 1 (701 foreground). Anchor unverified.

## Judge reviews

# Judge NJ16 — 79000639 (separate critical judge, did not sculpt)

Final scores: 3.5/4.0/3.5/3.0/3.5 = 3.5
Verdict: PASS
Largest discrepancy: 703 is modelled in cream trim material with stone rear ell, not pebble-dash stucco over stone with brick rear ell, and its east ell is deeper despite Sec.7 saying 703 is shorter.
footprintProblem: unsure-match

Identity: confident pair — exact Overture name 'Woodward Houses', footprint contains both attached houses; 701/703 split line inferred.
Justification: two attached 3-bay gabled houses with 703 about 3 ft lower, rear ells and box cornices match Photo 1 massing; regular side-hall doors and window bays, 701 larger openings, west-end windows; two dormers on 701 and one on 703, classical frontispieces, stairs, shutters and end/party chimneys present; WALL granite/stone [0.42,0.40,0.38] apt for 701 but 703 cream trim [0.88,0.83,0.72] is too pale/undifferentiated and brick ell absent; footprint contains both houses but split and ell depth are uncertain. Passes exactly at bar; materials fix is the priority round.
