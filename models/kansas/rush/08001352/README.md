---
nrhp_ref: 08001352
name: Lone Star School, District 64
state: kansas
county: rush
city: Bison
address: RR, 1 1/4 m. W. of Bison ave. M.
gers_id: f14226eb-dc80-412a-9660-75796fa0351e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; assumptive merged footprint
lon: -99.22178395
lat: 38.52347975
eave_height_m: 3.35
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001352
sculpt: sculpt.py
anchor:
  lon: -99.22178395
  lat: 38.52347975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002e76fbac32ce58c08ef62e94024343402e76fbac32ce58c0b867a730004343405e8da2bd30ce58c0b867a730004343405e8da2bd30ce58c08ef62e94024343402e76fbac32ce58c08ef62e9402434340
  bbox:
  - -99.221843
  - 38.5234433
  - -99.2217249
  - 38.5235162
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; assumptive merged footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001352 — Lone Star School, District 64

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD 3/4/3/4/2 = 3.2, footprintProblem merged — flag REMAINS (plan still compressed vs documented 13.5×6.7 m); stage-5 fix awaiting re-judge.

## Evidence

1879 one-room limestone school/church facing east, rectangular 32'3x22'1, sidewalls 11ft +7ft to peak, limestone blocks, wood-shingle gable roof, red-brick chimney at west gable peak; post-1903 wood-frame gable vestibule 12'2x12'1 on east front, pressed-tin cladding, concrete foundation, wood-shingle roof, double-hung window east, entry through south side with limestone slab step, carved star/inscription inside above original door (not modelled); west rear blank; N/S identical, 3 windows each, 4/4 double-hung, limestone lintels/sills, screens. Photos PDF not digitized (placeholder page) - text-only; photo list in Text PDF. Coal shed/outhouse contributing, not modelled (matched building only).

## Match decision

Chosen GERS `f14226eb-dc80-412a-9660-75796fa0351e` v2, score 25.4, dist 14.6 m,
area 83.3 m², sources OpenStreetMap, Microsoft ML Buildings. ASSUMPTIVE identity_held: only candidate, score 25.4, dist 14.6m, area 83.3m2 vs documented main+vestibule ~80m2; footprint 10.3x8.1m is a merged approximation of 13.5m total length x 6.7m width, so plan compressed/widened - flag footprint fit.
Anchor = footprint ring vertex-mean (-99.22178395, 38.52347975), never the NRHP point [-99.22178014999997, 38.52331163500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.3×8.1 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, dormers/porch/steps/signage masses as documented; lettering not modelled.
5. Fix within footprint (footprint-held, merged flag remains): plan rebalanced inside the 10.3×8.1 m footprint to the documented main:vestibule length ratio — schoolroom lengthened 6.7→7.47 m, vestibule shortened 3.6→2.83 m, documented 6.7 m schoolroom width and 11 ft + 7 ft heights kept; N/S windows respread over the longer schoolroom; pressed-tin vestibule given horizontal cladding seams and a concrete foundation course. Regression check vs stage-3: three windows N/S, east window, south door, blank west rear and west-peak chimney unchanged; no undocumented detail added to compensate for the footprint.

Eave 3.35m (11ft) + 2.15m (7ft) to peak = 5.5m total, documented; vestibule heights inferred lower from form. Overture height 2.93m rejected vs documented dimensions. Gaps/inference flagged in held_reason, match decision and
evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos (or text-only, where noted) were the evidence base.

## Judge reviews

# Judge — 08001352 Lone Star School, District 64

Independent judge (ks2), not the sculptor. Evidence: nomination Section 7 (cache-ks2-2;
Photos PDF not digitized, text-only) vs render of candidate.gltf. 1879 one-room limestone
school facing east, 32'3x22'1, sidewalls 11 ft plus 7 ft to peak, wood-shingle gable roof,
red-brick chimney at west gable peak, post-1903 wood-frame gable vestibule 12'2x12'1 on
the east front with pressed-tin cladding, concrete foundation, east double-hung window,
entry through the south side with limestone slab step, blank west rear, three 4/4 windows
each on identical north and south elevations.

Scores: 3/4/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: the merged footprint compresses the plan to 10.3x8.1 m against the documented roughly 13.5 m total length by 6.7 m width, so the limestone schoolroom is modelled far too short and the whole building too wide.
footprintProblem: merged

Critique: massing/roof 3 — gabled limestone block plus lower gabled east vestibule and
documented eave/peak heights are correct in form, but plan proportions are compressed.
Openings/bays 4 — three windows each north/south, east vestibule window, south vestibule
door and blank west rear follow the text. Features 3 — west-peak red-brick chimney,
limestone slab step and foundation course are modelled; pressed-tin vestibule reads as
plain pale cladding and the interior carved star/inscription is rightly not modelled.
Materials/color 4 — limestone, brown wood shingle and red-brick chimney match the
nomination. Footprint fit 2 — assumptive only candidate at 14.6 m; area is close but the
merged rectangle has the wrong aspect ratio for main block plus vestibule.

Regression/detail check: side windows are regular and evenly spaced with no overlap
regression; chimney silhouette at the west peak is correct, no dormers/signage/statue/
spire expected. Rematch or a footprint-shape correction is needed before proportions can
pass; do not add undocumented detail to compensate.

## Re-judge stage-5 (independent, not sculptor/fixer)
Evidence: Section 7 text-only (cache-ks2-2, Photos not digitized) vs stage-5 render, compared with stage-3.
Final scores: 3.5/4/3.5/4/2 = 3.4
Verdict: HELD
Largest discrepancy: merged 10.3x8.1 m footprint still compresses documented ~13.5 m total length x 6.7 m width; rebalanced main:vestibule ratio helps but plan proportions remain wrong.
footprintProblem: merged
Critique: massing/roof 3.5 (gabled limestone block + lower vestibule, documented heights), openings/bays 4 (three N/S, east window, south door, blank west), features 3.5 (west-peak red-brick chimney, slab step, tin seams + concrete course now read), materials/color 4 (limestone/brown shingle/red brick), footprint fit 2 (assumptive only candidate, merged wrong aspect, identity_held).
Regression/detail check: side windows regular/respread, no overlap vs stage-3; chimney silhouette correct, no dormers/signage/statue/spire expected, no undocumented detail added.
