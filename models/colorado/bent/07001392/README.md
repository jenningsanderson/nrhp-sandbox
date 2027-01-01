---
nrhp_ref: 07001392
name: Las Animas Post Office
state: colorado
county: bent
city: Las Animas
address: 513 6th St.
gers_id: 7a6b55a1-b363-4180-a2f2-a083415a529a
overture_version: 3
status: finished
held_reason: null
lon: -103.22304086
lat: 38.06614614
eave_height_m: 5.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001392.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001392.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001392
sculpt: sculpt.py
anchor:
  lon: -103.22304086
  lat: 38.06614614
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000005dec9a747ce59c08050cd9b790843404cbb3dad47ce59c0faf433507408434072ce3e4544ce59c02a79d047740843402af1ca3f44ce59c01b1593927908434005dec9a747ce59c08050cd9b79084340
  bbox:
  - -103.2231248
  - 38.0660486
  - -103.2229156
  - 38.0662112
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001392 — Las Animas Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1-story+basement square 60x60ft buff brick post office, granite steps brick walls, hipped metal roof front third+flat rear, entry hipped canopy posts, 8/8 sash pilasters limestone sills/lintel/cornice. Photo1 viewed.

## Match decision

Chosen GERS `7a6b55a1-b363-4180-a2f2-a083415a529a` v3, candidate #0, score 115.0, dist 0.0 m,
area 327.1 m², name Las Animas Post Office, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Las Animas Post Office'"].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-103.22304086, 38.06614614), never the NRHP point [-103.22301544899994, 38.06607352900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×18.3 m block on footprint axes (u at 179.6°,
   front at +v), hip roof, eave 5.4 m / total 7.2 m.
2. Openings/features: 4 front bays, 1 floor(s), rect windows, central door;
   features: canopy,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.8, 0.68, 0.5, 1] roof [0.4, 0.45, 0.45, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 07001392 Las Animas Post Office

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 4, openings/bays 3, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.70)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: pilasters and limestone sill/lintel/cornice detail weak and rear flat roof section not differentiated; square hipped massing/canopy match
footprintProblem: none
