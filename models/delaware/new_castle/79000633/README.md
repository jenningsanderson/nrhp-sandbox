---
nrhp_ref: '79000633'
name: Glynrich
state: delaware
county: new_castle
city: Wilmington
address: Mill Rd. and Race St.
gers_id: e6731bbf-91a0-4e1a-8b37-88118b4b1803
overture_version: 2
status: finished
lon: -75.58270251666666
lat: 39.73204475
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000633
anchor:
  lon: -75.58270251666666
  lat: 39.73204475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000045c1e7e24ae552c0c00c2142b7dd4340deef06874de552c00affd8dab1dd4340ce0017644be552c0417a2f63afdd43404523449e49e552c0452bf702b3dd434009d748b74ae552c0d9887148b4dd4340c2e567d949e552c0f6251b0fb6dd434045c1e7e24ae552c0c00c2142b7dd4340
  bbox:
  - -75.5828569
  - 39.7319149
  - -75.5826183
  - 39.7321551
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 79000633 — Glynrich

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` (massing / openings / materials);
stage-3 = candidate (byte-identical copy), status held pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Match decision

Identity confidence: confident for the Richard Richardson House — Overture name is that house, 4.8 m from NRHP point, footprint main+wing matches Sec.7 plan. Chosen GERS e6731bbf-91a0-4e1a-8b37-88118b4b1803 v2,
score 35.2, dist 4.8 m, area 267.6 m2,
Overture height 6.004698753356934, name 'Richard Richardson House', evidence ['dist 4.8m'].
NRHP point [-75.58270401299995, 39.73219829400006] (never the anchor). Anchor = footprint ring
vertex-mean (-75.58270251666666, 39.73204475), unverified.

## Evidence

Sec.7: "The Richard Richardson house is a two-story five-bay, center-hall, double pile with a lower single pile two-story wing at the east end. The exterior walls are of stone." "Three over-sized dormers dominate the front and rear slopes." "five-bay, hipped roof porch was added around 1900... supported by a dozen chamfered, turned and reeded posts"; Photos 2-4 facade/rear/end.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys/dormers/portico features as documented; lettering not modelled.

Form modelled: Stone main block (5 bays, 9/9 sash, shutters, 3 dormers front+rear, modillion cornice) + lower east wing (6/6, 2 dormers), hipped five-bay porch with central cross-gable pediment, three stuccoed end chimneys, blank end walls with gable windows.
Heights: eave 7.0 m, total 10.6 m (see sculpt.py
height note). Rendered with pipeline/render_gltf_png.py and viewed;
dormer/cross-gable placement fixed after render check, stage-3 re-saved
= candidate.

## Uncertainties

Brick Mill House (second contributing building, c.200 ft southeast per Sec.7) is NOT in this footprint and not modelled — needs its own match/model. Porch projects beyond footprint. Wing rear openings inferred. Anchor unverified.

## Judge reviews

# Judge NJ16 — 79000633 (separate critical judge, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: Brick Mill House, the second contributing building, is omitted; only the Richard Richardson House in the matched footprint is modelled.
footprintProblem: none

Identity: confident for the Richard Richardson House (Overture name exact, 4.8 m, main-plus-east-wing plan matches Sec.7/photos); incomplete for the whole Glynrich listing because Brick Mill House is separate.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): two-storey five-bay stone main block with lower east wing, gable roofs and three oversized dormers front/rear read correctly in render vs Photos 2-4; regular 9/9 facade/rear bays, wing 6/6, blank ends with gable windows; hipped five-bay porch with central pediment, shutters, modillion band and three stuccoed chimneys present though porch has fewer than the dozen posts described; WALL stone palette [0.36,0.33,0.30] with stone texture and grey roof is apt, trim cream plausible; footprint-rooted main+wing, porch projecting beyond footprint as in reality. No regularity/silhouette regression seen.
