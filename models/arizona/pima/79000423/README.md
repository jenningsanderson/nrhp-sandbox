---
nrhp_ref: '79000423'
name: Ronstadt House
state: arizona
county: pima
city: Tucson
address: 607 N. 6th Ave.
gers_id: 43f877b1-22e8-4148-97b1-6cee159ebaa1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.96897411
lat: 32.22932133
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000423
sculpt: sculpt.py
anchor:
  lon: -110.96897411
  lat: 32.22932133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ab3a504c03be5bc0d7e484645c1d4040f7e5cc7605be5bc0606c6b555c1d40409ecb796b05be5bc0fd9efded571d40405e58ed5003be5bc0741717fd571d40401c97715303be5bc0d28fe10c591d40404059e7ce02be5bc0bb4d1311591d404087365bd402be5bc09cb8663c5b1d4040229c604903be5bc048ba0b395b1d4040ab3a504c03be5bc0d7e484645c1d4040
  bbox:
  - -110.9690835
  - 32.2292459
  - -110.9689214
  - 32.2293821
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000423 — Ronstadt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story plastered-brick house, volcanic-rock basement/foundation, flat roof wide eaves boxed cornice, facade full-height octagonal columns joined by balcony with Sullivanesque hand-cast concrete ornament, second-floor arcaded porch on three sides (later closed in), raised basement. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `43f877b1-22e8-4148-97b1-6cee159ebaa1` v2, score 54.2, dist 10.8 m, area 202.9 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Ronstadt House'.
Identity: name-sim 1.00 'Ronstadt House' dist10.8m; footprint smaller than nomination 62x72ft — footprint governs.
Anchor = footprint ring vertex-mean (-110.96897411, 32.22932133), never the NRHP point [-110.96880750399998, 32.22933698800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.8×15.0 m modelled block (shrink 0.98/0.98 of footprint bbox where merged/oversize), u at -90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.86, 0.78, 0.66, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Second-floor arcaded porch/balcony wrapped onto three sides (decks, octagonal columns, arch panels, rails on front and both sides); volcanic-rock basement reassigned from near-black accent to roof material in volcanic tone, flat slab pale trim; photo chimney added capped at total height; steps to the raised front door; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 8.6 m / total 9.4 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 79000423 Ronstadt House (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3/3/3/2.5/3 = 2.9
Verdict: HELD
Largest discrepancy: second-floor arcaded porch/balcony only on front, not three sides; volcanic-rock basement renders as black band
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: two-story plastered-brick house, volcanic-rock basement/foundation, flat roof/wide eaves/boxed cornice, facade full-height octagonal columns joined by balcony with Sullivanesque ornament, second-floor arcaded porch on three sides (later closed), raised basement; photos also show a chimney and side arcaded porch.
- Render front+opposite: flat pale roof, boxed cornice band, five octagonal front columns and balcony rail legible; side/rear elevations are plain walls with generic windows, no arcaded porch wrap, ornament absent, chimney omitted, front door raised with no steps. Bowtie glazing; openings on modelled walls, none floating; no unevidenced dormer/signage.
- Materials: warm stucco/pale roof/dark glass plausible, but basement band uses accent near-black glass = black band, not volcanic rock. Footprint: named Ronstadt House dist 10.8 m but footprint smaller than nomination 62x72 ft, modelled 14.8x15.0 m, fit 3.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3/3.5/3/3 = 3.2
Verdict: HELD
Largest discrepancy: footprint smaller than nomination 62x72 ft (modelled 14.8x15.0 m) caps footprint fit at 3; second-floor arches oversized black panels
footprintProblem: too-small

Score order: massing/openings/features/materials/footprint.

Critique: Second-floor arcaded porch/balcony now wrapped on three sides (decks, octagonal columns, arch panels, rails front and both sides), plain rear correctly without arcade; volcanic-rock basement in roof material (volcanic tone) instead of near-black accent though still segmented dark banding, flat slab pale trim, photo chimney capped at total height, steps to raised front door. Accent dark glass only; Sullivanesque ornament absent.

Regression / detail check: vs stage-3: front-only arcade, black basement band, missing chimney/steps all addressed; openings on modelled walls and regular in rhythm, arch scale is the main detail excess; no unevidenced dormer/signage.
