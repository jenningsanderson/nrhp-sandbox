---
nrhp_ref: 06001285
name: Parkdale Baptist Church
state: arkansas
county: ashley
city: Parkdale
address: 127 Bride St.
gers_id: 4d179ee4-2b3d-4fb8-be37-12c83601cce9
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity held: assumptive/merged match, see README match decision'
lon: -91.5493626
lat: 33.12272592
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001285
sculpt: sculpt.py
anchor:
  lon: -91.5493626
  lat: 33.12272592
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000afe6a5072ae356c06f62ed94b38f4040734122122ae356c075255d8eb28f4040bcb1a03028e356c0ab80d657b28f4040699c3c1b28e356c09efaf664b48f4040e000e95127e356c056067a4db48f4040e0d2d62d27e356c0618e1ebfb78f404057d526a927e356c0434761cdb78f4040d43b269c27e356c030a8250cb98f4040bbbfd5952ae356c012bd8c62b98f40403782f9d02ae356c0219793abb38f4040afe6a5072ae356c06f62ed94b38f4040
  bbox:
  - -91.5494883
  - 33.1226301
  - -91.5492663
  - 33.122845
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity held: assumptive/merged match, see README
    match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001285 — Parkdale Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity_held (assumptive nearest, score 31.1). No judge scores claimed; awaiting independent judge.

## Evidence

1910 two-story frame Gothic Revival, modified cruciform plan, asbestos-shingle walls, composition-shingle roof, brick-pier foundation with lattice; south front gable flanked by recessed corner towers with double-pitched/pyramidal roofs and finials, small veranda entries under towers with metal awnings; front central bay two sets of four windows under pointed arch with tracery, flanking stacked pairs; cross-gable with four-window bays under tripartite pointed-arch windows; rear shed roof bisected by gable, four bays. Section 7 read; photo pages viewed.

## Match decision

Chosen GERS `4d179ee4-2b3d-4fb8-be37-12c83601cce9` v4, score 31.1, dist 8.9 m,
area 390.9 m², sources Microsoft ML Buildings.
nearest candidate, dist 8.9 m, score 31.1, margin 31.1, area 390.9 m2; cruciform outline and south Bride St front fit. Assumptive nearest-footprint match (score <34): identity_held.
Anchor = footprint ring vertex-mean (-91.5493626, 33.12272592), never the NRHP point
(-91.54932588599996, 33.12291705900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 7.0 m / total 11.2 m from nomination form and
photo proportion. Palette wall [0.78, 0.76, 0.7, 1], roof [0.32, 0.32, 0.34, 1], accent [0.22, 0.27, 0.34, 1],
texture shingle-wall. Gaps/inference: Tracery simplified to gothic window shapes; tower bracket/louver detail simplified.

## Judge reviews

# Judge — 06001285 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: front central stacked four-window pointed-arch bays with tracery and the twin recessed corner towers/veranda entries do not read clearly; central openings are single large gothic panels
footprintProblem: none

Cruciform massing, cross-gable, rear shed, two pyramidal-roofed towers with finials, awnings and shingle palette match Section 7/photo in outline, and the cruciform footprint supports the assumptive identity. Openings are aggregated rather than four-light tracery bays, tower bracket/louver and lattice-pier detail are simplified, and one tower dominates the render. Regression/detail: bay rhythm broadly symmetrical, no irregular added complexity; finials present (not spires), no signage/chimney/dormer documented.
