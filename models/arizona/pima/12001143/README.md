---
nrhp_ref: '12001143'
name: Tucson Medical Center
state: arizona
county: pima
city: Tucson
address: 5301 East Grant Rd.
gers_id: 51fe1467-4126-4db6-b44d-1e63b6ffb61d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held 3-building nomination, Patio Building only
lon: -110.87923591
lat: 32.25113289
eave_height_m: 4.2
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001143
sculpt: sculpt.py
anchor:
  lon: -110.87923591
  lat: 32.25113289
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000002000000200000000e3d186742b85bc0bb91c3712a2040406517b1f446b85bc0b55ec2572a204040c436f3f546b85bc002e264d12a2040402869595249b85bc0b5e8f8c32a204040348a405049b85bc0bbab68bd29204040699a66704ab85bc014afb2b629204040159c0b6d4ab85bc09809d000282040404ce3175e49b85bc03f06860728204040b723415d49b85bc0c803368c27204040b107495549b85bc01d28a6c1232040401c48725449b85bc0c49a255c232040404520a8644ab85bc0b25d46562320404027c2e1604ab85bc096c09c8f21204040e6a7dd5449b85bc0a7fd7b9521204040348a405049b85bc03ddd2f551f204040590dd30847b85bc08bd69b621f204040eecca90947b85bc0852dd1b41f2040408acbf10a44b85bc0bae46ec61f2040402bacaf0944b85bc0dea6e4411f2040402668dd5042b85bc06d61cc4c1f2040407966385442b85bc096da41db20204040d8857a5542b85bc0b3075a812120404091dc50e740b85bc08483bd892120404085bb69e940b85bc0d7c3978922204040bba3b55840b85bc02ac2f28c22204040a461e75c40b85bc0d6479682242040405cc98e8d40b85bc0acc8e880242040408c64349740b85bc02706370829204040f68ab84a41b85bc03e4805042920404014e97e4e41b85bc03d9ef1d82a204040d89c836742b85bc097a13bd22a2040400e3d186742b85bc0bb91c3712a20404005000000a28625d442b85bc01dcc817923204040a54522d948b85bc0cacd2676232040403a05f9d948b85bc05143650d282040403746fcd442b85bc0a441c01028204040a28625d442b85bc01dcc817923204040
  bbox:
  - -110.8795434
  - 32.2509539
  - -110.8789274
  - 32.2513076
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity_held 3-building nomination, Patio Building only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12001143 — Tucson Medical Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

Desert Sanatorium/TMC 1927-28 Pueblo Revival stucco brick, low Hopi-inspired massing; Patio Building U-shaped around central patio, steel windows, carved wood beams, copper domes; Arizona/Erickson buildings separate. NPS not digitized; substitute nomination form summary + TMC history read.

## Match decision

Chosen GERS `51fe1467-4126-4db6-b44d-1e63b6ffb61d` v3, score 90.0, dist 0.0 m,
area 1328.8 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
identity_held: point-in-footprint score90 area1329m2, one of 3 contributing buildings; modelled as U patio building, other two not in footprint.
Anchor = footprint ring vertex-mean (-110.87923591, 32.25113289), never the NRHP point
(-110.87914707799996, 32.25107619600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 46×26 m modelled mass on footprint axes
   (u at -2.5°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 4.2 m / total 5.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: U shrunk 46x26->40x22; domes now copper (roof mat, drum+stacked dome+finial) with pale flat roofs, carved viga corbels and open front loggia added. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.88, 0.8, 0.68, 1] roof [0.55, 0.32, 0.2, 1] accent(dark glass) [0.11, 0.15, 0.19, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 12001143 Tucson Medical Center

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: only Patio Building of 3-building nomination modelled; copper domes render as pale trim cones, not copper
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
U-shaped patio plan, low Hopi-inspired flat-roof massing, vigas and regular steel-window rhythm read well. Carved beams, dome material and Arizona/Erickson buildings absent. NPS not digitized/substitute evidence and complex identity cap footprint at 2.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: only Patio Building of 3-building nomination modelled; copper domes read as shallow brown cones, loggia/vigas not legible in render
footprintProblem: complex

### Critique
U-shaped patio building shrunk 46x26 to 40x22 m, domes now copper-coloured (roof mat [0.55,0.32,0.2], drum + stacked dome + finial) with pale flat roofs, carved viga corbels and open front loggia claimed. In render domes are shallow and openings sparse; stucco palette [0.88,0.8,0.68] plausible. NPS not digitized, substitute summary/history only. Point-in footprint 1329 m2 but Arizona/Erickson buildings absent, footprint capped at 2, complex.

### Regression / detail check
Vs stage-3: copper material and loggia/vigas added - improvement in intent, weak legibility, no window overlap regression; openings regular. Dome finials present (not spires/statues); no unevidenced signage/dormers.
