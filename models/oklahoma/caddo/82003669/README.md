---
nrhp_ref: '82003669'
name: Amphlett Brothers Drug and Jewelry Store
state: oklahoma
county: caddo
city: Apache
address: Evans and Coblake Aves.
gers_id: 78e98cf9-42a0-4181-8aa0-a6dfcb4de7c2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.36555762
lat: 34.89316248
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003669.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003669.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003669
sculpt: sculpt.py
anchor:
  lon: -98.36555762
  lat: 34.89316248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cd34ab88649758c020138486597241400d497721679758c0af15230159724140e9ba4b3d669758c0448a01124d724140d27eb5b4649758c0eae2db604d7241407f0a911d659758c041e8ead8527241408bd2ef0c649758c0a04c481053724140cd34ab88649758c02013848659724140
  bbox:
  - -98.3656696
  - 34.892977
  - -98.3654816
  - 34.8933571
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003669 — Amphlett Brothers Drug and Jewelry Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1902-08 Amphlett Brothers Drug and Jewelry Store, two-story load-bearing brick, 2 bays wide (north Evans front) x 5 bays long (west Coblake elevation), flat built-up roof, corbelled cornice and indented-panel parapet, recessed 45-degree corner doorway behind cast-iron corner post at NW, storefront+clerestory wrapping corner, sheet-metal corner turret with conical shingled cap and finial/flagpole, four projecting sheet-metal bay windows upstairs west with alternating arched sash windows, south one-bay storefront with metal awning, horizontal awning over north storefront. Photos 1-5 viewed.

## Match decision

Chosen GERS `78e98cf9-42a0-4181-8aa0-a6dfcb4de7c2` v4, score 90.0, dist 0.0 m,
area 480.3 m², sources Microsoft ML Buildings, margin 60.1.
score 90.0 point-in-footprint but outline merged with adjacent buildings (480m2 vs ~237m2 documented); modelled 7.8x30.6m documented building aligned to outline north/west edges, turret NW, merged mass flagged not sculpted.
Anchor = footprint ring vertex-mean (-98.36555762, 34.89316248), never the NRHP point
(-98.36557024999996, 34.89321130700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 2.8°,
   u -9.2..-1.4 m, v -9.3..21.3 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, awnings/porch/turret/signage as documented;
   lettering not modelled.

Heights eave 7.4 m / total 11.2 m from nomination description and
photo proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient (for 100002874, photos embedded in Text PDF; Photos PDF not digitized).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/2.5/3/3/2.5 = 2.80; Verdict: HELD.
Largest discrepancy: merged/oversize outline, documented building at NW corner; four projecting bay windows, storefront/clerestory wrap and awnings absent on visible elevations.
Fix: Four projecting west bay windows enlarged with arched front + side sash, cornice/sill caps; storefront+clerestory wrap enlarged on north and west (incl. south storefront), awnings deepened along north/west with slender supports. Merged/oversize outline, documented building at NW corner unchanged.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 82003669 Amphlett Brothers Drug and Jewelry Store
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-3 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: merged/oversize outline, documented building at NW corner; four projecting bay windows, storefront/clerestory wrap and awnings absent on visible elevations.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story brick 2x5-bay mass, flat roof, corbelled parapet and sheet-metal corner turret/conical cap present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: turret finial/flagpole present; bay-window rhythm must be restored in fix; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3.5/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged/oversize outline unchanged; bay windows/storefront wrap/awnings now present.
footprintProblem: merged
