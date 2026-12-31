---
nrhp_ref: 01000479
name: Smurthwaite House
state: arizona
county: maricopa
city: Phoenix
address: 1317 W. Jefferson
gers_id: 82209238-95c6-45ce-83e9-f4fdf3cc370d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.09006915
lat: 33.44676462
eave_height_m: 5.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000479
sculpt: sculpt.py
anchor:
  lon: -112.09006915
  lat: 33.44676462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000001e43119cc4055cc0d54ad70231b94040d7659d96c4055cc03b78dca62eb94040e3b732f2c3055cc024360eab2eb940408498f0f0c3055cc0bf709d352eb94040e35b0eaac3055cc0e8ef4a372eb9404019fca2a9c3055cc07d810f142eb94040e4a3c519c3055cc0653f41182eb94040e4a3c519c3055cc0d1ad7c3b2eb94040ea6399d9c2055cc0fa2c2a3d2eb9404013e346dbc2055cc0e2d0b6f52eb94040f63f65a1c2055cc00c5064f72eb94040f03a76abc2055cc04570123933b940403685df97c4055cc08d367d2c33b94040efa76b92c4055cc0d54ad70231b940401e43119cc4055cc0d54ad70231b94040
  bbox:
  - -112.0901251
  - 33.4467187
  - -112.0900043
  - 33.4468757
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000479 — Smurthwaite House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1897 Shingle Style 2.5-storey, brick first storey, wood-shingle upper walls, steep gambrel roof, large+two small hipped dormers front, inset porch, Palladian attic window, rear ell. Moved/rotated to face north. Photo 1 viewed.

## Match decision

Chosen GERS `82209238-95c6-45ce-83e9-f4fdf3cc370d` v2, score 18.4, dist 21.6 m,
area 177.9 m², margin vs next listed candidate 0.0.
nearest small east structures rejected; 178m2/6.3m west footprint fits 2.5-storey house by size/height, dist21.6m; identity_held reassignment.
Anchor = footprint ring vertex-mean (-112.09006915, 33.44676462), never the NRHP point
(-112.08977169299999, 33.44676576000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): true gambrel profile (steep lower/shallow upper slopes, pentagon gables) replacing stepped gables; large+2 small front dormers, Palladian arch in E gable, centre door bay de-overlapped, stouter porch columns, TEXTURE clapboard for wood-shingle upper walls (brick first storey band kept). Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 5.2 m / total 9.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.42, 0.3, 0.22, 1], roof [0.3, 0.24, 0.2, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture clapboard. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 01000479 Smurthwaite House

Scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: reassigned identity (21.6 m, score 18.4) plus stepped-gable approximation of steep gambrel
footprintProblem: wrong-building

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

2.5-storey massing, rear ell, three dormers, Palladian attic arch, inset/full porch slab on columns and chimney are present, but gambrel reads as two stacked gables, dormers sit on side slope rather than clearly front, and lower openings are oversized bowties. Palette from sculpt.py/README: brown walls with roof-material lower band for brick first storey, dark shingle roof, dark glass; TEXTURE=stucco does not read as wood shingle/brick.

Regression/detail: porch roof attached but columns thin/floating-looking, no accent-black band/chimney misuse, dormers/chimney documented/photo-supported, no signage. Footprint 2.5 (<3): nearest rejected and house reassigned by size/height convergence only, identity_held; wrong-building risk remains.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: reassigned identity (21.6 m, score 18.4) remains unproven; dormers sit awkwardly on gambrel slope
footprintProblem: wrong-building

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

True gambrel profile now reads in opposite view (steep lower/shallow upper slopes, pentagon gables) replacing stepped gables; Palladian attic arch, stouter porch columns, de-overlapped centre door present. Openings still sparse/shard-like in render and front dormers small on the slope. Palette/texture: brown wood-shingle upper walls (TEXTURE=clapboard), brick first-storey band, dark shingle roof. Regression/detail: dormers/chimney documented, no signage, porch attached; reassigned identity_held cap unchanged at footprint 2.5.
