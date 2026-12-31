---
nrhp_ref: 07000966
name: Crossett Municipal Building
state: arkansas
county: ashley
city: Crossett
address: 307-309 Main St.
gers_id: dc713823-b032-49a7-90de-312991b42cfe
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: assumptive/merged match, see README match decision'
lon: -91.96177489
lat: 33.1287163
eave_height_m: 5.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000966.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000966.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000966
sculpt: sculpt.py
anchor:
  lon: -91.96177489
  lat: 33.1287163
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002000000029965b5a8dfd56c05c74b2d47a90404053feff498dfd56c00adeebff779040408cc2894391fd56c06fbd01c1779040409e190e9590fd56c07d5d86ff74904040ac2f5c678dfd56c0f403b232759040402fb253628dfd56c04df38e5374904040281a5a538ffd56c0c59ff2f972904040ab6e3f2a8ffd56c0e256410c74904040f1fdc34c91fd56c084544090729040407a85aa3d91fd56c056664aeb6f904040b83f72c68bfd56c0387bb1417090404030d5cc5a8afd56c037bd303e71904040544f8b668afd56c001b8a34973904040532faea78cfd56c0018a9125739040400b6943b48cfd56c0a6666a6d7590404048bb760e8afd56c0b8d15b9775904040adf6b0178afd56c0cf3b0444779040401da622ba8cfd56c07bad3a6178904040ff5e65c88cfd56c0cde7dced7a904040593739d78bfd56c07fd4cb947b9040400533a6608dfd56c0117cc2c881904040e911fea089fd56c0ed5d280582904040cbca40af89fd56c0ec996f8e8490404087252f7c8efd56c00480194284904040405fc4888efd56c01aa20a7f86904040c80e852a90fd56c0156f09658690404009cd64ee90fd56c02f39494e81904040c39f3c878dfd56c0f9ddcf8481904040c48833758dfd56c08471265c7e904040d98a47f391fd56c0841502147e904040aff490df91fd56c0f1d7648d7a90404029965b5a8dfd56c05c74b2d47a904040
  bbox:
  - -91.9620331
  - 33.1284155
  - -91.9615252
  - 33.1291045
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: assumptive/merged match, see README
    match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000966 — Crossett Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity_held (assumptive nearest, score 27.5); merged footprint. No judge scores claimed; awaiting independent judge.

## Evidence

1953 Art Deco brick municipal building, continuous concrete foundation, mainly flat roof, center crowned by pyramidal roof with decorative (copper) cupola over historic jail; north end library/police, center offices/courtroom, south fire department; west front: projecting north and south ends with limestone friezes, recessed wings with six three-paned awning windows each side of showpiece center entrance (limestone surround/frieze, flowerbeds, flagpole), limestone sills/accents; south facade large fire-truck/ambulance bays; east rear entrance and 1980s east extensions of north/south ends in similar materials. Section 7 read; photo pages viewed.

## Match decision

Chosen GERS `dc713823-b032-49a7-90de-312991b42cfe` v4, score 27.5, dist 12.5 m,
area 1677.0 m², sources Microsoft ML Buildings.
nearest candidate, dist 12.5 m, score 27.5, margin 8.0, area 1677.0 m2, 32-point outline: merged footprint including east extensions (and possibly adjacent mass) - identity_held, footprint_problem merged. West Main St front and N-S linear plan fit; model occupies western/central portion, east additions lower.
Anchor = footprint ring vertex-mean (-91.96177489, 33.1287163), never the NRHP point
(-91.96162182499995, 33.12831660100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 5.0 m / total 10.4 m from nomination form and
photo proportion. Palette wall [0.52, 0.32, 0.26, 1], roof [0.42, 0.44, 0.45, 1], accent [0.78, 0.74, 0.66, 1],
texture brick. Gaps/inference: East merged outline simplified to two lower additions; frieze lettering not modelled; awning windows as panels.

## Judge reviews

# Judge — 07000966 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: west showpiece centre entrance with limestone surround/frieze, projecting ends and six awning windows each side, plus south fire-truck bays, are essentially absent in the render
footprintProblem: merged

Long flat-roofed brick massing, lower east additions and small central pyramidal cupola are present, but openings/features are far below the documented Art Deco municipal front; frieze lettering absent and awning windows/fire bays do not read. Footprint is a 32-point merged outline including east extensions/possibly adjacent mass, identity assumptive. Regression/detail: no window regularity to assess on front, cupola silhouette too small, no signage; complexity is lower than evidence, not regression.
