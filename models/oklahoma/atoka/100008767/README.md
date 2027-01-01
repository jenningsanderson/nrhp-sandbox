---
nrhp_ref: '100008767'
name: Claud Collier Chevrolet & Buick Company
state: oklahoma
county: atoka
city: Atoka
address: 115 East Court St.
gers_id: 3076b063-1d92-41da-9580-4bd64c2c450d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.12724445
lat: 34.3861005
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008767
sculpt: sculpt.py
anchor:
  lon: -96.12724445
  lat: 34.3861005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b4661a03210858c0fd0c141d6e3141403a4ceaba260858c04956348c71314140c845b588280858c0236b685e693141404260e5d0220858c0d82148ef65314140b4661a03210858c0fd0c141d6e314140
  bbox:
  - -96.127474
  - 34.3859233
  - -96.1270149
  - 34.3862777
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008767 — Claud Collier Chevrolet & Buick Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): full-height showroom glass front + office entry, side/rear windows, parapet coping; still inferred/not-digitized, no evidence upgrade claimed; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 2/2/2/2/4 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

NPS Text+Photos PDFs not digitized (placeholder PNGs). Substitute: Oklahoma Historical Society 2023 press release read: constructed 1949, small-town post-WWII auto dealership, prominent showroom windows to street, well-defined service and sales departments, prominent corner lot just outside downtown. Modelled style-level: flat-roof showroom block with full-height glass front, sign band/canopy, service department with large bay doors on side, office entry. No photo viewed; materials/form inferred from property type and footprint, flagged.

## Match decision

Chosen GERS `3076b063-1d92-41da-9580-4bd64c2c450d` v2, score 90.0, dist 0.0 m,
area 1001.8 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint area 1002m2 margin 78.7; rotated rectangle 34.1x29.4m dealership block.
Anchor = footprint ring vertex-mean (-96.12724445, 34.38610050), never the NRHP point
(-96.12727899999999, 34.38611100000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -20°,
   u -17.0..17.0 m, v -14.5..14.5 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 4.6 m / total 5.4 m from nomination form and photo
proportion. Palette WALL [0.78, 0.7, 0.6, 1] / ROOF [0.4, 0.38, 0.36, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture concrete. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100008767 Claud Collier Chevrolet & Buick Company
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/2/4 = 2.4
Verdict: HELD
Largest discrepancy: not digitized, no photo viewed; style-level inferred dealership (showroom glass, sign band/canopy, service bays) from press release/property type only, unverifiable
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Flat-roof dealership block point-in footprint score 90, honestly flagged inferred. Cannot pass without nomination evidence.
Regression/detail check: Showroom/service openings regular, no spurious dormers/chimney; signage inferred blank band.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2/2/2/4 = 2.40
Verdict: HELD
Largest discrepancy: not digitized, no photo viewed; style-level inferred dealership (showroom glass, sign band/canopy, service bays) from press release/property type only, unverifiable
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): full-height showroom glass front + office entry, side/rear windows, parapet coping; still inferred/not-digitized, no evidence upgrade claimed; addressing judge largest discrepancy…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
