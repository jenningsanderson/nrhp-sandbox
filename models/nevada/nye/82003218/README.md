---
nrhp_ref: 82003218
name: Board and Batten Cottage
state: nevada
county: nye
city: Tonopah
address: Prospect St.
gers_id: bd4a9f5b-d29c-4b98-b039-33ca494032f3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23047985
lat: 38.0646874
eave_height_m: 3.5
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003218
anchor:
  lon: -117.23047985
  lat: 38.0646874
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005c9e18a3bf4e5dc0ca24d9d946084340982f2fc0be4e5dc01c7920b248084340c7968a32c04e5dc0ec1c5e6b4a084340c160eddec04e5dc016d05504490843402c2b4d4ac14e5dc07590d783490843405b1f7b62c24e5dc0d0b3fe3b47084340c2c2499abf4e5dc0071be8eb430843405d73a2b8be4e5dc030f081c2450843405c9e18a3bf4e5dc0ca24d9d946084340
  bbox:
  - -117.2306143
  - 38.0645728
  - -117.2303907
  - 38.0647711
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003218 — Board and Batten Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Single-story frame T-plan five-room cottage, intersecting hipped roof, moderate boxed overhangs, moulded cornices, board-and-batten main body, shiplap rear extension, symmetrical east main facade about single entry with two windows each side (boarded 1980), full-width open porch removed, second porch at T intersection removed (rear photo 1980 viewed).

## Match decision

Nearest 7.1 m assumptive, 227 m2 - large for cottage, may include rear extension/lot merge; flagged.
Anchor = footprint ring vertex-mean (-117.23047985, 38.0646874),
never the NRHP point [-117.23044405999997, 38.06482763100007]. Footprint 227.0 m2,
dist 7.1 m, score 32.9, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (board), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.5 m, total 5.9 m. One story; hip ridge inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): T-plan modelled inside the oversize merged trace (main board-and-batten body with vertical battens and intersecting hip, narrower shiplap rear stem with horizontal siding bands and its own hip, symmetrical main facade: central entry, two dark windows each side, steps); trace itself retained and still flagged merged-oversize - modelled cottage no longer fills the whole 227 m2 outline. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003218 Board and Batten Cottage

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 227 m2 trace is large for the T-plan cottage and the rear extension reads as a blank slab; symmetrical east facade (entry, two windows each side) and intersecting hip are not legible.
footprintProblem: merged-oversize

## Assessment
Board texture present; footprint likely includes extension/lot merge, flagged in README.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Verify/trim merged trace, model T-plan intersecting hips, restore east symmetry and board-and-batten vs shiplap rear distinction.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Modelled inside 227m2 merged trace, roof dominates.
footprintProblem: too-big

Assessment: T-plan intersecting hip, symmetrical entry+2win/side, battens/shiplap rear now.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
