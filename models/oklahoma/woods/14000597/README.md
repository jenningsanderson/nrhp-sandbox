---
nrhp_ref: '14000597'
name: Waynoka Telephone Exchange Building
state: oklahoma
county: woods
city: Waynoka
address: 200 S. Main St.
gers_id: 62b6a095-e0fc-4b77-ac66-806d15b4ebeb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.88064028
lat: 36.58338413
eave_height_m: 3.7
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000597
sculpt: sculpt.py
anchor:
  lon: -98.88064028
  lat: 36.58338413
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000905500425ab858c08f5f2e98ae4a4240e83235095eb858c06b1382b0ae4a4240e22d46135eb858c0791563aaaa4a4240e8c2a3e85cb858c03e59d6a2aa4a42402a841fe65cb858c0010ddbbbab4a424001b221495ab858c0611514abab4a4240905500425ab858c08f5f2e98ae4a4240
  bbox:
  - -98.8807419
  - 36.5833324
  - -98.8805089
  - 36.5834561
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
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

# 14000597 — Waynoka Telephone Exchange Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): east entry with stepped surround + medallion, 2 metal-sash bays E, 5 W / 4 N / 2 S windows + steel door, pointed pilasters all round, fluted lintels, dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/2/3/3/4 = 3.0, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized (placeholder), Text-embedded colour photos viewed. 1931 one-part Art Deco commercial block 67x33ft with 12x20ft south-west ell (L footprint), concrete-block skim stucco, flat roof concrete coping, walls 12ft with entrance towers east and north-west, shallow pointed pilasters, stepped lintels with three-part fluting, 18in reeded band below roofline all round, east main entry 12ft stepped surround with swag/medallion, 2 metal-sash 3x4 bays east, plain south with 2 windows + steel door, west 5 windows, north stepped ends + inset centre with enclosed bays/lintels remaining.

## Match decision

Chosen GERS `62b6a095-e0fc-4b77-ac66-806d15b4ebeb` v4, score 90.0, dist 0.0 m,
area 227.1 m², sources Microsoft ML Buildings. score 90 point-in-footprint area 227m2 margin 66.2; L outline matches documented 20.4x10.1m + ell exactly in plan.
Anchor = footprint ring vertex-mean (-98.88064028, 36.58338413), never the NRHP point
(-98.88060399999995, 36.58340500000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -8.7..11.7 m, v -2.2..8.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 3.7 m / total 4.6 m from nomination form and photo
proportion. Palette WALL [0.8, 0.72, 0.6, 1] / ROOF [0.42, 0.4, 0.38, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture stucco. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 14000597 Waynoka Telephone Exchange Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Art Deco stepped entry surround with swag/medallion, pointed pilasters, fluted lintels and reeded band barely read; metal-sash bays sparse in render
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): L-plan one-part commercial block with entrance towers, flat roof/coping and stucco walls matches Text-embedded photos; point-in L footprint score 90. Photos PDF not digitized.
Regression/detail check: Windows regular sparse, entrance towers present, no spurious dormers/chimney; Deco detail simplified.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: Art Deco stepped entry surround with swag/medallion, pointed pilasters, fluted lintels and reeded band barely read; metal-sash bays sparse in render
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): east entry with stepped surround + medallion, 2 metal-sash bays E, 5 W / 4 N / 2 S windows + steel door, pointed pilasters all round, fluted lintels, dark glass; addressing judge…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
