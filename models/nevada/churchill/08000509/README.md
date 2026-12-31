---
nrhp_ref: 08000509
name: Cottage Schools, The
state: nevada
county: churchill
city: Fallon
address: 255 E. Stillwater Ave.
gers_id: 029e0b8f-6920-4fd5-98a5-0ddcb617772c
overture_version: 4
status: finished
held_reason: null
lon: -118.77347484166667
lat: 39.47185625833333
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000509
anchor:
  lon: -118.77347484166667
  lat: 39.47185625833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002f956d9681b15dc0d3f47e4864bc43402f956d9681b15dc0623fd53263bc43408326d3b27fb15dc0cd7ffe3163bc4340b9c667b27fb15dc0087e0a3664bc4340a74709b07eb15dc0087e0a3664bc4340138832af7eb15dc084efa25467bc43408970ddde7fb15dc019af795567bc43408970ddde7fb15dc0b3b5be4868bc43404d970f5281b15dc04875954968bc43404d970f5281b15dc04e66176767bc4340c37fba8182b15dc0e325ee6767bc4340583f918282b15dc067b4554964bc43402f956d9681b15dc0d3f47e4864bc4340
  bbox:
  - -118.7735907
  - 39.4717772
  - -118.7733572
  - 39.4719326
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000509 — Cottage Schools, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

The Cottage Schools (1938-39), 255 E Stillwater Ave, Fallon. Evidence: NPS Text Section 7 read; Photos PDF NOT digitized (PNG placeholder), no Mapillary used - text describes identical plan in detail. Three identical one-story stucco Spanish Eclectic schools in semi-circle; THIS model is one cottage (nearest footprint): shortened-cross plan, entry hall + two classrooms, cross-hipped composite-shingle roof, chimney near rear, arched entry in porch, side ribbon windows of sixteen vertical casements with two rows square panes above, front two small casements framing arch, four-panel steel casements flanking projecting entry arm, large rectangular stucco insets on front, three concrete entry steps. Other two cottages NOT modelled.

## Match decision

Assumptive flagged: chosen 029e0b8f (271 m2, 16.9 m, score 23.1) nearest of three near-identical cottage footprints (260/258 m2 at 21.5/27.1 m); cross-shaped outline converges with shortened-cross plan. Complex flag: one of three identical buildings modelled. Anchor unverified.
Anchor = footprint ring vertex-mean (-118.77347484166667, 39.47185625833333),
never the NRHP point [-118.77344753299997, 39.471624922000046]. Footprint 271.3 m2,
dist 16.9 m, score 23.1, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.4 m. Eave 4.2/ridge 6.4 m from one-story classroom form + ribbon-window height in text; Overture height 5.1 m noted.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: one of three cottages, 16-casement ribbons collapsed, weak insets/entry casements): each side ribbon subdivided into 16 regular vertical casements plus two rows of 16 square panes, framed stucco insets on the front main walls, four-panel casements with square-pane row on both entry-arm sides, entry step. Still explicitly one-of-several: the other two identical cottages are not modelled (single chosen footprint). Regression: extents unchanged; triangle count rises from the documented pane subdivision. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 08000509 Cottage Schools, The

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/4/3 = 3.30
Verdict: HELD
Largest discrepancy: One of three identical cottages only; sixteen-casement ribbon windows collapse to a few large panes and front stucco insets/entry-arm casements barely read.
footprintProblem: one-of-several

## Assessment
Shortened-cross plan, cross-hipped roof, arched porch entry, chimney and stucco Spanish Eclectic palette present; cross outline converges. Photos not digitized, text-judged.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Model/flag all three cottages or keep one-of-several explicit; subdivide ribbon into 16 casements+square panes, add insets, flanking steel casements, steps.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/4/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: One of three identical cottages only; the other two in the semi-circle are not modelled (single chosen footprint), and the cross-hipped roof overhang is heavy for the one-story stucco mass.
footprintProblem: one-of-several

Assessment: Shortened-cross plan, cross-hipped roof, arched porch entry with steps, chimney, each side ribbon subdivided into 16 regular vertical casements plus two rows of 16 square panes, framed stucco insets on the front main walls, and four-panel casements with square-pane row on both entry-arm sides all read against Section 7 (photos not digitized). Stucco Spanish Eclectic palette correct.
Regression/detail check vs stage-3: Ribbon subdivision is regular/repeated, not irregular overlapping complexity; extents unchanged. No dormer/cupola invented; chimney silhouette correct.
