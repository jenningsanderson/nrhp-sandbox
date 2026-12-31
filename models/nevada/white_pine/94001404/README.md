---
nrhp_ref: 94001404
name: American Legion Hall
state: nevada
county: white_pine
city: McGill
address: 24 Fourth St.
gers_id: 7c8a0a76-2bea-4800-8c12-23cfa3e08c81
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.7790248
lat: 39.4037124
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001404
anchor:
  lon: -114.7790248
  lat: 39.4037124
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000484442a5dbb15cc02347df49b0b34340004a8d1addb15cc0a338ec63aab34340a81e6970dbb15cc038b64368a9b34340f0181efbd9b15cc0b8c4364eafb34340484442a5dbb15cc02347df49b0b34340
  bbox:
  - -114.7791201
  - 39.4036074
  - -114.7789295
  - 39.4038174
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001404 — American Legion Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). c.1918 American Legion Hall 1-story balloon-frame shiplap, hipped asphalt (orig wood shingle) roof exposed curved rafter ends flared eaves, shed porch central main facade square posts crossed-plank balustrade 4 steps W, central S door transom, 5x 6/6 sash E/W walls (Photo 1).

## Match decision

score 39.5 at 0.5m margin 15.9. Chosen 7c8a0a76-2bea-4800-8c12-23cfa3e08c81 v2, 200.4 m2, dist
0.5 m, score 39.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 0.5m']. Anchor = footprint ring vertex-mean (-114.7790248, 39.4037124),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 19.6x8.6 m
   (frame u at 69 deg) + wings/roof per evidence.
2. Openings/features: 5 front / 2 side bays,
   1 story, principal entry.
3. Materials/refinement: clapboard texture, palette from text/photos,
   features: porch, brackets, steps, chimney; sign lettering not modelled.

Heights: eave 3.6 m, total 5.4 m (text/photos;
Overture height 5.206631183624268). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

Porch shrunk to central bay with square posts, crossed-plank balustrade, 4 steps at west end; flared eaves with exposed rafter ends; shiplap (clapboard) texture; five 6/6 sash on E/W end walls only, central south door with transom; undocumented chimney removed.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 94001404 American Legion Hall

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 2.90)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Porch runs full-length like a veranda; documented porch is a central shed porch with crossed-plank balustrade. Hip roof elongated, flared eaves/curved rafters token.

Fixes for next round:
- Shrink porch to central bay, square posts, crossed-plank balustrade, 4 steps west
- Flared eaves with exposed curved rafter ends; shiplap texture
- 5x 6/6 sash on E/W walls only; central south door with transom; remove invented chimney if undocumented

## Stage-5 fix (2026-12-30)

Porch shrunk to central bay with square posts, crossed-plank balustrade, 4 steps at west end; flared eaves with exposed rafter ends; shiplap (clapboard) texture; five 6/6 sash on E/W end walls only, central south door with transom; undocumented chimney removed.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 2.5, features 3.5, materials/color 3.0, footprint fit 3.5 (mean 3.10)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Central shed porch with crossed balustrade now correct, but hip remains elongated, side 6/6 sash are token dots and flared eaves/curved rafters barely read.
