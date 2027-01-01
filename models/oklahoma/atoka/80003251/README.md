---
nrhp_ref: '80003251'
name: Masonic Temple
state: oklahoma
county: atoka
city: Atoka
address: 301 Court St.
gers_id: 0ef4d286-40cf-4000-aab4-3b4c62f257a7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint, sub-block inferred
lon: -96.12499987
lat: 34.38549283
eave_height_m: 11.4
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003251
sculpt: sculpt.py
anchor:
  lon: -96.12499987
  lat: 34.38549283
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000000f1f227ffa0758c037386cb64d314140742fe69df90758c02b5ca0ee4d31414046836ff5f70758c03ea8305b573141409ed9098afa0758c06dca709758314140f7668aeffa0758c09202b0a6573141404c4f58e2010858c0d1f93aba5b314140fff62b53020858c008ffc7ae593141408689ab6f050858c0ddd506825b314140cedce808050858c018e87f5e5d3141409dc541f8060858c041d7be805e314140553ebac7080858c0aa4ab615563141400f1f227ffa0758c037386cb64d314140
  bbox:
  - -96.1255359
  - 34.3851841
  - -96.1245092
  - 34.3856965
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint, sub-block
    inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003251 — Masonic Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): symmetrical 5-bay 2nd/3rd windows, arched stained-glass top floor, marble inlays, pilasters, two entries, west plate/half windows + entries, cornice dentils, deepened brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/3/2/2/2 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (NE exterior, rear oblique). Three-storey red-brick Masonic Temple approx 51x95ft NE corner Court/Pennsylvania, brick pilasters, decorative cornice enclosing marble slab with masonic emblem/'Masonic Temple' (lettering not modelled), art-nouveau stained-glass third-storey front windows, symmetrical 2nd/3rd windows, marble inlays south facade between floors, front plate glass + two entries, west plate window/half windows/two entries, later aluminium storefront/awning south, west windows bricked.

## Match decision

Chosen GERS `0ef4d286-40cf-4000-aab4-3b4c62f257a7` v2, score 90.0, dist 0.0 m,
area 2644.8 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in 2645m2 merged block; documented 15.5x29m modelled as sub-block at NRHP point, merged mass excluded, identity_held.
Anchor = footprint ring vertex-mean (-96.12499987, 34.38549283), never the NRHP point
(-96.12485448799998, 34.385379717000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -16°,
   u -2.0..13.5 m, v -24.0..5.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 11.4 m / total 12.4 m from nomination form and photo
proportion. Palette WALL [0.46, 0.24, 0.17, 1] (deepened stage-5) / ROOF [0.32, 0.3, 0.29, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 80003251 Masonic Temple
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: merged block 2645m2 identity_held sub-block modelled; marble emblem slab, art-nouveau stained glass, pilasters/cornice and marble inlays barely read, red brick pale
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-storey 51x95ft temple mass with symmetrical windows/plate glass coded, but merged footprint and blank side walls dominate.
Regression/detail check: Windows regular symmetrical, lettering absent, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: merged block 2645m2 identity_held sub-block modelled; marble emblem slab, art-nouveau stained glass, pilasters/cornice and marble inlays barely read, red brick pale
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): symmetrical 5-bay 2nd/3rd windows, arched stained-glass top floor, marble inlays, pilasters, two entries, west plate/half windows + entries, cornice dentils, deepened brick + dark…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
