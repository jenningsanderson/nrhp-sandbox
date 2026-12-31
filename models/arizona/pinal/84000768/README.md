---
nrhp_ref: '84000768'
name: All Saint's Church
state: arizona
county: pinal
city: Oracle
address: AZ 77
gers_id: 9b38c9d5-c8c3-4a71-84a2-b37291f67998
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.7665101
lat: 32.60977035
eave_height_m: 4.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000768
sculpt: sculpt.py
anchor:
  lon: -110.7665101
  lat: 32.60977035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000052431b800db15bc0709e454a0e4e4040d5a8d1f50eb15bc09f083df60e4e40408d83a6800fb15bc09bb3999e0b4e40400b1ef00a0eb15bc06c49a2f20a4e404052431b800db15bc0709e454a0e4e4040
  bbox:
  - -110.7665712
  - 32.6097091
  - -110.766449
  - 32.6098316
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000768 — All Saint's Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

1901 Oracle Union Church (All Saint's): small one-storey coursed-rubble stone, gabled parapets against steep asbestos-shingle gable roof, north front arched entry offset east + arched stained-glass window centrally, gabled hood king-post truss brackets over entry, small Mission Revival bell tower above frontispiece, flared buttressed parapet, east/west three openings each (tripartite stained centre west), rear oculus stained glass, rubble buttresses, stuccoed rear wall.

## Match decision

Chosen GERS `9b38c9d5-c8c3-4a71-84a2-b37291f67998` v2, score 16.2, dist 70.8 m,
area 101.2 m², sources OpenStreetMap, Microsoft ML Buildings. named 'Oracle Union Church' footprint chosen, 70.8m from NRHP point (point toward street/steps), 101m2 fits small church; nearer 230m2 unnamed rejected; identity_held distance.
Anchor = footprint ring vertex-mean (-110.76651010, 32.60977035), never the NRHP point
(-110.76591783999999, 32.609283885000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.98, 0.02, 0.98) of footprint extents
   (-5.86, 5.86, -4.33, 4.33) m, u at 74.6°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): bell tower rebuilt as Mission frontispiece tower (arched bell openings three faces, flared cap, cross finial, total 10.55 m) instead of small pyramid behind gable, stepped gabled front parapet + flared buttressed corners, entry hood centred on offset door with king post/tie beam/brackets, stucco rear panel with oculus on its face.

Palette WALL [0.56, 0.49, 0.42, 1] texture `stone` (documented material), ROOF [0.42, 0.41, 0.4, 1],
ACCENT [0.45, 0.35, 0.55, 1]. Heights eave 4.6 m / total 10.6 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 84000768 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Mission Revival bell tower/frontispiece is reduced to a small pyramid cap behind the gable; gabled/flared parapets missing
footprintProblem: none

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Small coursed-rubble stone church, steep gable, arched/gothic openings (three per side, wider centre), rear oculus, buttresses and entry hood/steps match named 101 m2 footprint. Entry hood lacks king-post truss/brackets; rear stucco wall undifferentiated; tower arch is on a plain box.

## Regression / detail check
Regression/detail: side openings regular with tripartite centre emphasis; oculus present; tower silhouette is main detail shortfall.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: bell tower/frontispiece is on far face in standard render and rear stucco wall reads plain; tower legibility limited from this angle
footprintProblem: none

### Critique
Mission frontispiece tower rebuilt with arched bell openings on three faces, flared cap and cross finial (10.55 m), stepped gabled front parapet/flared buttressed corners, king-post entry hood centred on offset door, stucco rear panel with oculus; coursed-rubble stone, steep gable, tripartite side openings and buttresses match named 101 m2 footprint.

### Regression / detail check
vs stage-3: small pyramid cap behind gable replaced by proper tower silhouette in geometry, side openings regular with centre emphasis, oculus retained; no invented features.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Mission Revival bell tower/frontispiece still reads as a small cap with cross behind the gable; stepped parapet reads as slats and rear oculus is not legible in either render view
footprintProblem: none

Bell tower rebuilt with arched openings/flared cap/cross to 10.55 m, stepped gabled front parapet and flared buttressed corners added, entry hood centred on offset door with king post/tie beam/brackets, stucco rear panel present. Coursed-rubble stone, steep gable and arched/gothic openings match Section 7 and the named footprint fits, but the tower silhouette remains token at model scale.

Regression/detail: side openings regular with tripartite centre, no invented chimney/dormer; tower is present (height verified in geometry) but barely legible, and parapet stepping is over-complex slats rather than a clean gabled parapet.
