---
nrhp_ref: '99001087'
name: Gate School
state: oklahoma
county: beaver
city: Gate
address: Jct. of 4th and Texas
gers_id: d126bab6-779e-4d2b-affc-4b2698a2ed87
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -100.057178
lat: 36.85484803
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001087
sculpt: sculpt.py
anchor:
  lon: -100.057178
  lat: 36.85484803
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010600000003000000010300000001000000090000007940d994ab0359c0f6549808656d424096fac3e0ab0359c0f6549808656d4240eaf81ee4ab0359c0f68b2320706d42402375f16db00359c0a38dc81c706d4240cf76966ab00359c0dee4b7e8646d42404634cbafb00359c0dee4b7e8646d4240b274f4aeb00359c0bcd28d0b626d424019219793ab0359c0a490bf0f626d42407940d994ab0359c0f6549808656d42400103000000010000000b00000087b88322a70359c0f80d5d9a6c6d4240b63c201aa70359c054a29174726d4240f82bae3ba70359c0e9616875726d4240106e7c37a70359c023b6604e756d424055e0bfd4aa0359c071afcc5b756d4240de95b8e9aa0359c0d15ed8f5666d4240c28b193ca70359c084656ce8666d4240990c6c3aa70359c065bc523b686d424035817dcfa30359c0ad82bd2e686d424059e432c9a30359c040d4c78d6c6d424087b88322a70359c0f80d5d9a6c6d424001030000000100000005000000139d6516a10359c0622ea9da6e6d42403c1c1318a10359c0e4761ecb716d4240ee8f9cf1a20359c025389ac8716d4240c410efefa20359c0a4ef24d86e6d4240139d6516a10359c0622ea9da6e6d4240
  bbox:
  - -100.0573067
  - 36.854703
  - -100.0568717
  - 36.855144
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001087 — Gate School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937-38 WPA single-story yellow-brick school, L footprint, gymnasium base with barrel-arch roof, flat roof behind parapet concrete cap, darker brick base courses, south central recessed paired doors transom + bronze WPA shield, large paired 1/1 windows south, tiered six-part classroom/gym windows, rear original red-brick body parget-coated with corbelled cap + 3 square piers, 1959 concrete-block north addition lower, 1947 clay-tile/stucco shop east, two 7 ft yellow-brick entrance piers; photo viewed.

## Match decision

Chosen GERS `d126bab6-779e-4d2b-affc-4b2698a2ed87` v2, score 61.9, dist 3.1 m,
area 2550.0 m², sources OpenStreetMap, name Gate School.
score 61.9 dist 3.1 exact name 'Gate School', multipolygon 2550 m2 in 3 parts (main L, gym west, shop east) modelled as three masses; identity confident, footprint complex/multipolygon.
Anchor = footprint ring vertex-mean (-100.05717800, 36.85484803), never the NRHP point
(-100.05685453899997, 36.85498307000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.0×49.0 m block (centre offset 7.800000000000001,8.399999999999999 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.
5. Judge fix (stage 5): Stage 5 fix: rebuilt on the actual L footprint outline - west leg in thirds (south classrooms, centre parget original body with three west piers and two-rank windows, lower 1959 north addition) and east gymnasium leg with segmented barrel-arch roof, eight tiered windows north/south and east egress doors; shop retained east/north; undocumented chimney removed.

Heights eave 4.8 m / total 7.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 99001087 Gate School
Independent judge (separate from sculptor, tranche ok1-2). Evidence: cache-ok1-2 nomination Text Section 7 + Photos; candidate.gltf rendered with pipeline/render_gltf_png.py (painter-sort occlusion discounted where sculpt.py coding was checked).
Scores: 3/3/2/3/3 = 2.8
Verdict: HELD
Largest discrepancy: gymnasium barrel-arch roof is modelled as a low hip and the three masses read as disconnected flat slabs, with the L-shaped main plan and rear red-brick/parget body not expressed.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Single-storey yellow-brick main block with flat parapet/concrete cap, darker base, south recessed paired entry with WPA shield panel, large paired windows, entrance piers, gym and east shop masses are present at the exact-name multipolygon footprint. Tiered classroom/gym windows are sparse, 1959 north addition and rear body/piers are absent, and shop/gym junctions are unresolved.
Regression/detail check: Windows regular but underscaled/sparse; barrel-roof silhouette is the main regression, chimney present, no spire/dormers, WPA lettering absent.
