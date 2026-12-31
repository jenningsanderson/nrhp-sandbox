---
nrhp_ref: '82000332'
name: St. Mary's Catholic Church
state: idaho
county: canyon
city: Caldwell
address: 616 Dearborn
gers_id: db6c9ef8-6ae2-4f37-b1db-7df17b09d8b8
overture_version: 2
status: finished
held_reason: null
footprintProblem: one-of-several
identity_confidence: medium-high
lon: -116.69242835
lat: 43.66440673
eave_height_m: 7.2
total_height_m: 24.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000332
sculpt: sculpt.py
anchor:
  lon: -116.69242835
  lat: 43.66440673
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000084e3e8e04f2c5dc0a555e35b0ed545409bddff6c502c5dc04c38f4160fd545403b110e07532c5dc0cb7fed050bd545402376b7fc512c5dc0b47169a109d545404d37e4fa522c5dc0b477a11408d54540f495f6bc512c5dc05c4c7d6a06d54540d16927944f2c5dc0311d84ca09d5454078f01307502c5dc0951007640ad54540ae51c5434e2c5dc0887082250dd545402b6d718d4f2c5dc05814c0de0ed5454084e3e8e04f2c5dc0a555e35b0ed54540
  bbox:
  - -116.6925676
  - 43.6642583
  - -116.6922769
  - 43.664523
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 82000332 — St. Mary's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (judge fix), `stage-6.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 6. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

red brick Italianate Romanesque Revival, rectangular main block front-facing gable parapet elbows corner pilasters, left of facade 80ft tall 13ft square outset tower side entry Seventh Street low hipped roof, round arch/circle motifs, centered pair double doors shallow vaulted portico coffered arch entablature Tuscan columns, pair small round-arched dark lights each side hood molds, large stained oculus over portico, blind arcade corbel table below parapet, round-arched hood-molded nave windows, tower lights levels oculi paired narrow round-arched louver openings, small ells sides. Photo view from east.

## Match decision

chosen candidate1 dist4.0m area334m2 28.3x15.2m nave rectangle over candidate0 SE complex 504m2 (adjacent hall/school fabric); point at junction, nave+tower identity by size/orientation. One-of-several split outlines.
Anchor = footprint ring vertex-mean (-116.692428350, 43.664406730), never the NRHP point
(-116.69238938999996, 43.66428248400007). Overture 2026-12-16.0, GERS db6c9ef8-6ae2-4f37-b1db-7df17b09d8b8 v2,
score 36.0, dist 4.0m, area 334.3m2.
footprintProblem: one-of-several. Identity confidence: medium-high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 137deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 7.2 m / total 24.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.27, 0.2, 1], roof [0.32, 0.28, 0.24, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: tower side (left/NW) inferred from photo; ells simplified; total is tower height. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Solid portico block removed: open four-column portico with entablature slab; door and oculus centred on the facade, blind-arcade arch recesses and corbel-table band below the parapet flanking the oculus; cross moved from tower to front gable peak. footprintProblem: one-of-several. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Stage-6 fix (2026-12-31)

Facade/portico/oculus scaled up under the nave roof: portico entablature widened/raised (5.6–6.15 m), paired Tuscan columns r0.32, vaulted arch opening seated between columns, doors enlarged, oculus enlarged to 2.6 m and rebuilt as a 9-row round disc (was plus-shaped) centred over the portico in the raised parapet gable (peak 11.8 m, cross re-seated), blind arcade moved up flanking it, nave windows enlarged. Wall baseColorFactor white (texture carries colour; brick no longer squared/darkened). footprintProblem: one-of-several. Verified no-arg `sculpt.py` run (uv); `candidate.gltf` copied to `rounds/stage-6.gltf` and byte-identical (cmp), rendered at 4 azimuths and regression-checked against stage 5. Plain sash dark glazing [0.10,0.14,0.18] retained. JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 4.0/3.5/2.5/4.0/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Solid portico block, missing vaulted arch, oculus and blind arcade, and cross placed on the tower instead of the gable
footprintProblem: one-of-several

Final scores: 3.5/3.5/3.0/4.0/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Front facade, vaulted portico and oculus are compressed under the steep nave roof and read at miniature scale
footprintProblem: one-of-several

Final scores: 3.5/3.5/3.5/4.0/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Tower cap is a steep pyramid rather than the documented low hipped roof and the portico vault reads as a solid dark mass
footprintProblem: one-of-several
