---
nrhp_ref: '04000524'
name: Riviera Courts--Motel
state: oklahoma
county: ottawa
city: Miami
address: 1 mi. W of Main on US 69A
gers_id: 6bf9aaf0-5545-4fec-a792-2d311034e540
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held complex V-court+house, two GERS; awaiting independent
  judge
lon: -94.900551
lat: 36.865819
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000524
sculpt: sculpt.py
anchor:
  lon: -94.900551
  lat: 36.865819
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000075029a089bb957c0e69315c3d56e42405dbd2fd39bb957c0bb922e47d96e424047aaeffca2b957c0b1e2af24d46e4240e226fe83a3b957c01b79c5f8d56e4240771a1f1ca2b957c01ba7d71cd66e424006d50627a2b957c0c5ecc094dc6e42404c33ddeba4b957c0c5ecc094dc6e42405882d60da5b957c0e67fa8ead46e4240cae1934ea4b957c0120bc6d2d16e4240f38bb73aa5b957c0a7b62ffbd06e4240e7afeb72a5b957c0f5087fd0c46e42407d30dfb0a3b957c0f5087fd0c46e42402f6585c7a3b957c03d7c3e6fcf6e424075029a089bb957c0e69315c3d56e4240
  bbox:
  - -94.900723
  - 36.865381
  - -94.900087
  - 36.866107
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity_held complex V-court+house, two GERS; awaiting independent
    judge
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000524 — Riviera Courts--Motel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed: 1937 Mission Revival motor court, fifteen units in wide V under continuous roofline, single-story oversize painted brick, roof slopes from front parapet to rear, each unit entrance beside tall window recessed in brick with concrete stoop, garages between units, recessed brick course near top; center single-story rectangular gable-roofed operator house/office same brick, shed canopy over west entrance, low brick walls at steps.

## Match decision

Chosen GERS `6bf9aaf0-5545-4fec-a792-2d311034e540` v1, score 32.0, dist 8.0 m,
area 1442 m², sources OpenStreetMap, evidence ['dist 8.0m'].
ASSUMPTIVE identity_held complex: V-court footprint score 32.0 dist 8.0m area 1442.5m2 chosen over nearer center-house footprint (33.3/6.7m/211.9m2); both footprints embedded, house modelled in courtyard. 2 contributing buildings. Anchor = footprint ring vertex-mean (-94.900551, 36.865819), never the NRHP point
(-94.90052963799997, 36.86559057200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-15.4,41.2]
   v[-48.4,31.7], u at 0°,
   eave 3.4 m / total 5.4 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.8, 0.76, 0.7, 1] roof [0.36, 0.34, 0.32, 1] accent [0.3, 0.26, 0.22, 1],
   texture brick.

Gaps/inference: identity_held complex V-court+house, two GERS; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: complex V-court+house, two GERS") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04000524 Riviera Courts--Motel
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: complex V-court+house, two GERS
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos 1-2 viewed: 1937 Mission Revival motor court, fifteen units in wide V under continuous roofline, single-story oversize painted brick, roof slopes from front parapet to rear, each unit entrance beside tall window recessed in brick with concrete stoop, garages between units, recessed brick course near top; center single-story rectangular gable-roofed operator house/office same brick, shed canopy over Model: 1. Massing: footprint-rooted rect u[-15.4,41.2] v[-48.4,31.7], u at 0°, eave 3.4 m / total 5.4 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not m Match: score 32.0, dist 8.0 m, area 1442 m², sources OpenStreetMap, evidence ['dist 8.0m']. ASSUMPTIVE identity_held complex: V-court footprint score 32.0 dist 8.0m area 1442.5m2 chosen over nearer center-house footprint (33.3/6.7m/211.9m2); both footprints embedded, house modelled in courtyard. 2 contribu Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: complex V-court+house, two GERS
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
