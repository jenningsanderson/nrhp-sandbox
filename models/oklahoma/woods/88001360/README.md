---
nrhp_ref: '88001360'
name: Alva Armory
state: oklahoma
county: woods
city: Alva
address: Choctaw and Third Sts.
gers_id: 94e05329-8bef-424f-9d39-e6b46ed55a4a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.66151873
lat: 36.80626976
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001360
sculpt: sculpt.py
anchor:
  lon: -98.66151873
  lat: 36.80626976
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000653497c052aa58c02e6b07c83c674240f60604df59aa58c06422a5d93c674240cc8756dd59aa58c0af06280d3567424097a2a6a759aa58c0af06280d35674240a2da96b759aa58c0ed5e93da3067424062f1400958aa58c0ab9d17dd30674240df6e490e58aa58c0dcdf34d82f674240bda4d6a054aa58c0411b6fe12f6742404027ce9b54aa58c0b7a7f5c830674240b2721e0453aa58c0bdace4be30674240f3339a0153aa58c01576acad33674240e89f85a952aa58c0b06884c833674240653497c052aa58c02e6b07c83c674240
  bbox:
  - -98.6617353
  - 36.8061476
  - -98.6612953
  - 36.8065445
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001360 — Alva Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): segmental-arch entry with sequential insets, metal windows two rows all faces, extra garage arches, stepped pilasters, patterned band, drill gable parapets + crenel caps, deepened brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/2/2/2/3 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (front N and side NE). 1936 WPA Alva Armory, rectangular 133x121ft coursed red brick, drill-floor unit high ceiling with arched roof and gable parapets plus two-storey garage/office unit flat parapet elsewhere, crenelated concrete parapet caps, main entry south recessed in segmental arch with sequential brick insets, metal-encased windows, four garage doors south over segmental archways plus three garage entries elsewhere, stepped pilasters with molded concrete caps, patterned brickwork above second-storey windows, masonry insets.

## Match decision

Chosen GERS `94e05329-8bef-424f-9d39-e6b46ed55a4a` v2, score 47.2, dist 10.6 m,
area 1606.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 47.2 dist 10.6m area 1607m2 name Alva Armory (historic) margin 47.2; bbox 39x44m vs documented 40.5x36.9m, identity confident, footprint oversize flagged.
Anchor = footprint ring vertex-mean (-98.66151873, 36.80626976), never the NRHP point
(-98.66136109299998, 36.80663833300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -19.0..19.0 m, v -10.0..30.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.2 m / total 9.6 m from nomination form and photo
proportion. Palette WALL [0.46, 0.24, 0.17, 1] (deepened stage-5) / ROOF [0.36, 0.34, 0.33, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 88001360 Alva Armory
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/2/3 = 2.4
Verdict: HELD
Largest discrepancy: arched drill roof/gable parapets, segmental-arch entry/garage doors, stepped pilasters and patterned brickwork barely read; red brick pale, bbox 39x44m vs 133x121ft
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Rectangular armory mass named Alva Armory score 47.2, garage/entry openings coded on far face, but two-storey garage/office vs drill unit hierarchy flattened.
Regression/detail check: Garage arches regular where visible, crenelated caps weak, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: arched drill roof/gable parapets, segmental-arch entry/garage doors, stepped pilasters and patterned brickwork barely read; red brick pale, bbox 39x44m vs 133x121ft
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): segmental-arch entry with sequential insets, metal windows two rows all faces, extra garage arches, stepped pilasters, patterned band, drill gable parapets + crenel caps, deepened…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
