---
nrhp_ref: '83000192'
name: Daniel, Dr. James W., House
state: georgia
county: evans
city: Claxton
address: 102 N. Newton St.
gers_id: c019d288-694a-4811-86b5-1b9652ab39fd
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive main-block-only footprint 12.7m score 27.3, porch/carport
  beyond footprint (final judge: publishable only as held, no leaveOffMap)'
lon: -81.9053392
lat: 32.16348925
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000192
sculpt: sculpt.py
anchor:
  lon: -81.9053392
  lat: 32.16348925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a30392b0ef7954c09331e312ec1440400828c3a7ef7954c0219edb3aee14404013e11577f27954c0cdcd925bee144040aebce47ff27954c040619a33ec144040a30392b0ef7954c09331e312ec144040
  bbox:
  - -81.905426
  - 32.1634544
  - -81.9052524
  - 32.1635241
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; assumptive main-block-only footprint 12.7m score 27.3,
    porch/carport beyond footprint (final judge: publishable only as held, no leaveOffMap)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000192 — Daniel, Dr. James W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

Dr. James W. Daniel House (1910): 1.5-story Georgian Revival cottage with Craftsman influence, central hall, wrap-around porch front/south/north with square wooden columns and Craftsman balustrade, carport on north side, brick pier foundation (5ft at rear, lattice between piers), heart-pine weatherboarding, asbestos shingle roof, double doors with oval beveled glass, double-hung sash with decorative glass, four fireplaces. Photo 1 (front view, photographer facing southwest) viewed.
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `c019d288-694a-4811-86b5-1b9652ab39fd` v4, score 27.3, dist 12.7 m,
area 117.6 m², sources Microsoft ML Buildings.
Nearest candidate 12.7m, score 27.3, area 117.6m2, 16.2x7.3m main block (porch/carport outside footprint, modelled beyond it and flagged); 240.2m2 candidate at 27.8m and 197.7m2 at 29.2m rejected by distance. Assumptive, identity_held; footprint likely main-block-only.
Anchor = footprint ring vertex-mean (-81.9053392, 32.16348925), never the NRHP point
(-81.90511809899994, 32.16351703400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.2×7.3 m frame (u at 358.5°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): shortened elongated block 16→13 m, enlarged wrap-around porch (front+sides, 0.34 m square columns — fixing box-argument order — Craftsman rail) and north carport, deepened weatherboarding; footprint still main-block-only/assumptive, unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 3.4 m / total 6.2 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `clapboard` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 83000192 (independent judge j-ga9, separate from sculptor)

Scores: 2.5/2.5/2.5/3/2.5 = 2.6
Verdict: HELD
Largest discrepancy: assumptive main-block-only footprint (12.7 m, score 27.3; porch/carport modelled beyond it) with a 16 m elongated block; wrap-around porch and north carport are too small versus Photo 1
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Section 7 + Photo 1 viewed. Square porch columns, Craftsman rail, carport, dormers, chimneys and oval-glass door are coded, but render walls are blank, roof/porch proportions are stretched, and 1.5-story cottage scale is inflated. Footprint 117.6 m2/16.2x7.3 m excludes porch/carport, hence unsure-match (also too small for whole building). Regression/detail: front openings regular in code; dormers present, no signage; chimney scale acceptable.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3/2.5/3/3/2.5 = 2.8
Verdict: HELD
Largest discrepancy: assumptive main-block-only footprint (12.7 m, score 27.3; porch/carport modelled beyond it) and the wrap-around porch columns/rail still do not dominate the front as in Photo 1
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Stage-5 improvement vs stage-3: elongated block shortened 16 to 13 m, wrap porch/carport enlarged, dormers/chimneys present, weatherboarding deepened — but long side wall blank and oval-glass door not readable. Regression/detail: front openings regular, dormers documented, no signage. Publishable only as held with unsure-match flag.
