---
nrhp_ref: '79000636'
name: Schoonover, Frank E., Studios
state: delaware
county: new_castle
city: Wilmington
address: 1616 Rodney St.
gers_id: 7c3ef31e-ff7c-4791-a2c7-54945e9bb24b
overture_version: 2
status: finished
lon: -75.55945336666666
lat: 39.756401233333335
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000636.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000636.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000636
anchor:
  lon: -75.55945336666666
  lat: 39.756401233333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000540328a1cfe352c095d5743dd1e043400d85741dcfe352c0efc4515ed0e0434019332ec1cee352c0770481dfd0e04340ba5ba32fcee352c01fbfb7e9cfe04340e5e324decbe352c01de15927d3e043408b3963f3cce352c01c3746fcd4e04340540328a1cfe352c095d5743dd1e04340
  bbox:
  - -75.5595477
  - 39.756345
  - -75.5593181
  - 39.7564998
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 79000636 — Schoonover, Frank E., Studios

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` (massing / openings / materials);
stage-3 = candidate (byte-identical copy), status held pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Match decision

Identity confidence: confident — point-in-footprint, score 90, footprint length/depth matches four-studio block at SE corner of Shallcross/Rodney. Chosen GERS 7c3ef31e-ff7c-4791-a2c7-54945e9bb24b v2,
score 90.0, dist 0.0 m, area 148.5 m2,
Overture height 5.942745208740234, name None, evidence ['point-in-footprint', 'dist 0.0m'].
NRHP point [-75.55938494199995, 39.75641576400005] (never the anchor). Anchor = footprint ring
vertex-mean (-75.55945336666666, 39.756401233333335), unverified.

## Evidence

Sec.7: "four equally-sized, contiguous studios with individual front entrances... faced with pebble-dash stucco encased in decorative-framing members which give the appearance of medieval half-timber construction. A slate-shingle roof of a main gable and four cross gables surmounts the one-story structure... Triple, double-hung, 25-over-6 windows are located on the sides and rear... transom-lit doorway... pavillion illuminated by skylights and double, double-hung, 6-over-6 windows... each studio contains a brick fireplace"; Photos 1-2 exterior.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys/dormers/portico features as documented; lettering not modelled.

Form modelled: One tall story, pebble-dash stucco with dark half-timber framing, slate main gable + four cross gables (one per studio), four transom-lit doors with pavilion windows and link canopies, triple studio windows sides/rear, brick chimney + skylight per studio.
Heights: eave 3.6 m, total 7.4 m (see sculpt.py
height note). Rendered with pipeline/render_gltf_png.py and viewed;
dormer/cross-gable placement fixed after render check, stage-3 re-saved
= candidate.

## Uncertainties

Footprint notch at west studio front (recessed in outline) — cross-gable pavilion modelled aligned with the other three, projecting into the notch. Front orientation taken as footprint v- side; Photo 1 caption says facade faces southwest, which does not square with footprint axis — flagged. Anchor unverified.

## Judge reviews

# Judge NJ16 — 79000636 (separate critical judge, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: West studio pavilion and full-width foundation plinth project beyond the recessed west footprint notch, and facade orientation vs Photo 1 southwest caption is unresolved.
footprintProblem: unsure-match

Identity: confident building (point-in-footprint, four-studio block at Rodney/Shallcross), orientation flagged in README.
Justification: one tall storey, slate main gable with four cross gables (one per studio) matches Photo 1 silhouette; four transom-lit doors with flanking pavilion windows, gable windows, triple rear/side studio windows regular and well placed; half-timber uprights/mid-rail, link canopies, skylights and four chimneys present, though chimneys use stucco wall material not brick and half-timbering is sparse; WALL pebble-dash stucco [0.78,0.72,0.62], dark slate roof and near-black timber accent apt; footprint length/depth fits but west notch/plinth projection lowers fit. No regularity regression.
