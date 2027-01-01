---
nrhp_ref: '83002141'
name: Science Hall
state: oklahoma
county: woods
city: Alva
address: Northwestern Oklahoma State University
gers_id: f2fa6973-fa2d-42c0-a139-883815e2d0c2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.66853509
lat: 36.79665816
eave_height_m: 11.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002141
sculpt: sculpt.py
anchor:
  lon: -98.66853509
  lat: 36.79665816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006506e055c5aa58c025862ef2fc6542407f5d972bcdaa58c0e4f2c418fd6542407958a835cdaa58c016a3aeb5f7654240b0a5ec99caaa58c05e6919a9f76542408dfd1b6acaaa58c0f975960ff76542407cc91011c8aa58c0d5fbd703f7654240524a630fc8aa58c0d50f45dcf765424095a1855fc5aa58c08716d9cef76542406506e055c5aa58c025862ef2fc654240
  bbox:
  - -98.668775
  - 36.7966008
  - -98.6682944
  - 36.7967864
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002141 — Science Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): regular window bands 3 floors all elevations (centre bay left to towers), arched tower windows, stone quoins, crenellation all round, end doors, deepened red brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/2/2/2/4 = 2.6, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (south and SW views). 1906-07 three-storey red-brick Science Hall (now Fine Arts/Ryerson Hall) 72x146ft, Jacobean Revival, tower either side of main entrance, crenellation along roofline, rectangular windows in bands with continuous white-stone sills/labels, white stone stringcourses and corner quoins, recessed pointed-arch main entrance in white stone, doors at each end. Named Science Hall Building candidate 52.8m away rejected: that is the newer science building; Ryerson Hall footprint is this building renamed 2019.

## Match decision

Chosen GERS `f2fa6973-fa2d-42c0-a139-883815e2d0c2` v1, score 104.6, dist 0.0 m,
area 789.1 m², sources OpenStreetMap. score 104.6 point-in-footprint area 789m2 name Ryerson Hall (=Science Hall renamed), margin 86.4; outline 42.8x20.5m vs documented 44.5x21.9m excellent.
Anchor = footprint ring vertex-mean (-98.66853509, 36.79665816), never the NRHP point
(-98.66857910799996, 36.79665229900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -21.4..21.5 m, v -4.0..14.2 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 11.0 m / total 12.4 m from nomination form and photo
proportion. Palette WALL [0.45, 0.23, 0.17, 1] (deepened stage-5) / ROOF [0.34, 0.32, 0.31, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 83002141 Science Hall
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/2/4 = 2.6
Verdict: HELD
Largest discrepancy: entrance towers render as roof chimneys, window bands are thin lines, pointed-arch entrance/quoins/stringcourses absent, red brick pale
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-storey Jacobean block footprint excellent (42.8x20.5 vs 44.5x21.9, name Ryerson Hall score 104.6) and crenellation present, but facade hierarchy lost.
Regression/detail check: Window bands regular, crenellation present, towers misread as chimneys, no spurious dormers.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: entrance towers render as roof chimneys, window bands are thin lines, pointed-arch entrance/quoins/stringcourses absent, red brick pale
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): regular window bands 3 floors all elevations (centre bay left to towers), arched tower windows, stone quoins, crenellation all round, end doors, deepened red brick + dark glass; a…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
