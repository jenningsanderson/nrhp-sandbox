---
nrhp_ref: '78003368'
name: Post Trader's Storehouse
state: arizona
county: pima
city: Tucson
address: 5354 E. Fort Lowell Rd.
gers_id: e4f67138-99bd-4fd3-bcab-ebf588911f0d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive nearest; text not digitized
lon: -110.87830521
lat: 32.26104191
eave_height_m: 4.0
total_height_m: 4.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003368
sculpt: sculpt.py
anchor:
  lon: -110.87830521
  lat: 32.26104191
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000a3a025d934b85bc0d4939e8e6c2140407fc40a1236b85bc05d4997a36c2140409d22d11536b85bc0fe5a03006c214040de6d837f36b85bc03a1790076c2140406107848c36b85bc065e42cec692140405b7226b737b85bc0ed9925016a21404013c3c4d537b85bc0974c5f19652140407f7c53a236b85bc00e97660465214040f6c65a8d36b85bc054ad85596821404085251e5036b85bc071ac8bdb682140407f3ad4a535b85bc04d32cdcf68214040a39d899f35b85bc09a6db8d9692140400ff857ea34b85bc0e23323cd69214040a3a025d934b85bc0d4939e8e6c214040
  bbox:
  - -110.8784079
  - 32.2608953
  - -110.8782256
  - 32.2611279
publishable: false
footprint_problem: too-big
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
    iteration continues; identity_held assumptive nearest; text not digitized
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003368 — Post Trader's Storehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text not digitized; inventory/photos: adobe/stucco tan with burnt-adobe parapet trim, rectangular one-story, flat roof with parapet, porch, two rooms (main 15'9x19'10, second 15x16), storehouse of Alling/Post Trader across road from room 14. Evidence quality: NPS Text PDF not digitized (stub); Photos/inventory sheet viewed in cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `e4f67138-99bd-4fd3-bcab-ebf588911f0d` v1, score 24.6, dist 15.4 m, area 215.8 m², sources OpenStreetMap, candidate name None.
Identity: nearest 15.4m score24.6 assumptive, size convergence with inventory dimensions.
Anchor = footprint ring vertex-mean (-110.87830521, 32.26104191), never the NRHP point [-110.87831292599998, 32.26126700400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×20.1 m modelled block (shrink 0.78/0.78 of footprint bbox where merged/oversize), u at 0°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.8, 0.68, 0.52, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Block shrunk to the documented two small rooms (9.6x6.0 m modelled, stepped parapets per room); burnt-adobe parapet trim reassigned from near-black accent to roof material in burnt-adobe tone, flat/porch slabs pale trim; porch kept attached at the smaller scale; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 4.0 m / total 4.5 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 78003368 Post Trader's Storehouse (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 2.5/2.5/2/2.5/2 = 2.3
Verdict: HELD
Largest discrepancy: modelled 13.4x20.1 m block far larger than documented two small rooms; burnt-adobe parapet trim renders black
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence quality: Text not digitized; inventory/photos only. Adobe/stucco tan, burnt-adobe parapet trim, rectangular one-story, flat roof/parapet, porch, two rooms (main 15'9x19'10, second 15x16 ft). Photo shows small low storehouse with porch.
- Render front+opposite: rectangular flat-roof form and attached full-width porch legible, openings regular dark glass with bowtie shards, none floating; but scale is roughly double documented room dimensions and porch/window rhythm is generic. No unevidenced chimney/dormer/signage.
- Materials: tan stucco/pale roof correct, parapet band uses accent near-black glass = black band, not burnt adobe. Footprint: assumptive nearest 15.4 m, identity_held, 216 m2 footprint shrunk 0.78 still too big, fit 2.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: assumptive nearest footprint identity_held caps footprint fit at 2.5 despite model now at documented two-room size (text not digitized)
footprintProblem: too-big

Score order: massing/openings/features/materials/footprint.

Critique: Block shrunk to documented two small rooms (9.6x6.0 m modelled, stepped parapets per room), porch attached at smaller scale in opposite render, openings flat strip panels on modelled walls. Burnt-adobe parapet trim in roof material (burnt-adobe tone) instead of near-black accent, flat/porch slabs pale trim, accent dark glass only. Window rhythm still generic and large relative to walls.

Regression / detail check: vs stage-3: oversize block and black parapet band fixed, no evidenced feature deleted; openings regular, residual shards painter-sort strip artifacts; no unevidenced chimney/dormer/signage.
