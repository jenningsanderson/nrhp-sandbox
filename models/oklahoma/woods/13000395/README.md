---
nrhp_ref: '13000395'
name: Hotel Bell
state: oklahoma
county: woods
city: Alva
address: 505 Barnes
gers_id: c4c41ccb-54bf-4dcc-a241-cb08675cd92d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint, core at north
  sub-block; Photos PDF not digitized (Text photos used)
lon: -98.66595555
lat: 36.80527
eave_height_m: 19.0
total_height_m: 20.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000395.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000395.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000395
sculpt: sculpt.py
anchor:
  lon: -98.66595555
  lat: 36.80527
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000032a77fa9caa58c0ee72b62517674240b02b1cf79caa58c08979fb181867424037e911fea0aa58c03baea12f1867424084e27d0ba1aa58c072fbe59315674240a85c3c17a1aa58c0cb23c9bd0a6742405c44ca059daa58c09b9f2cc60a674240032a77fa9caa58c0ee72b62517674240
  bbox:
  - -98.6660822
  - 36.8050153
  - -98.6658304
  - 36.8054256
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint, core at north
    sub-block; Photos PDF not digitized (Text photos used)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000395 — Hotel Bell

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): 6-bay N/S + 3-bay E/W windows floors 2-6, 3 north entrances + 3 plate windows, cast-stone cap shields, dentils, deepened dark-red brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/1/2/2/2 = 2.0, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized (placeholder), Text-embedded colour photos viewed. Six-storey dark-red facing-brick Hotel Bell core 42x67ft, flat concrete roof, Classical Revival three-part north/east elevations: base with cast-stone footing/belt, 3 entrances + 3 plate store windows north, shaft floors 2-5 with 6 bays north / 3 bays east of 1/1 wood windows, sixth-storey cap with cast-stone shield/badge ornaments, dentil course and cast-stone parapet coping, south/west utility-brick checkerboard over concrete frame (6 bays S, 3 W floors 3-6), small penthouse by south parapet, steel flagpole, chimney shaft on south wall. Removed 1971 south annex not modelled.

## Match decision

Chosen GERS `c4c41ccb-54bf-4dcc-a241-cb08675cd92d` v1, score 90.0, dist 0.0 m,
area 997.3 m², sources OpenStreetMap. score 90 point-in-footprint area 997m2 merged with adjacent south/west buildings; documented 12.8x20.4m core modelled at north end of outline, merged mass excluded, identity_held.
Anchor = footprint ring vertex-mean (-98.66595555, 36.80527000), never the NRHP point
(-98.66587045799997, 36.80536834600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -10.0..10.0 m, v 4.5..17.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 19.0 m / total 20.2 m from nomination form and photo
proportion. Palette WALL [0.42, 0.2, 0.15, 1] (deepened stage-5) / ROOF [0.3, 0.29, 0.28, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 13000395 Hotel Bell
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/1/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: merged footprint 997m2 with adjacent buildings, core modelled at north end; six-storey window bays (6 north/3 east), entrances/store windows and cast-stone cap ornaments absent in blank tower render
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Tall hotel core mass with penthouse, flagpole and chimney shaft present, but dark-red brick renders pale blank and three-part Classical Revival elevations do not read. Identity_held merged.
Regression/detail check: No window regularity to verify, penthouse/flagpole present, no spurious dormers; shield/dentil detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: merged footprint 997m2 with adjacent buildings, core modelled at north end; six-storey window bays (6 north/3 east), entrances/store windows and cast-stone cap ornaments absent in blank tower render
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): 6-bay N/S + 3-bay E/W windows floors 2-6, 3 north entrances + 3 plate windows, cast-stone cap shields, dentils, deepened dark-red brick + dark glass; addressing judge largest disc…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
