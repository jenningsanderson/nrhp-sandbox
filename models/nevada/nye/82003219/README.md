---
nrhp_ref: 82003219
name: Board and Batten Miners Cabin
state: nevada
county: nye
city: Tonopah
address: Oddie Ave.
gers_id: 914cc2cd-5a09-41e0-8837-9ab84c56090b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.231209
lat: 38.069487450000004
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003219
anchor:
  lon: -117.231209
  lat: 38.069487450000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dac87553ca4e5dc08a8164f0e608434025cade52ce4e5dc0b57c13f9e408434061fc34eecd4e5dc00ffc5ef9e208434016fbcbeec94e5dc0b57c13f9e4084340dac87553ca4e5dc08a8164f0e6084340
  bbox:
  - -117.231343
  - 38.0694267
  - -117.231075
  - 38.0695477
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

# 82003219 — Board and Batten Miners Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Wood-frame miners cabin on sloping site, two adjacent levels, board-and-batten, double-pitched (gable) and shed roofs, wood shingles on pitched roof, corrugated metal on shed, stovepipe, varied independent windows, doorways in both gable walls, east entry under small pitched canopy approached by wooden stair, separate stone cellar not modelled (photo 1980 viewed).

## Match decision

Nearest 11.4 m assumptive (named Pace, 22.4x7.1 m) - long for a cabin, may be merged/converted; flagged unverified.
Anchor = footprint ring vertex-mean (-117.231209, 38.069487450000004),
never the NRHP point [-117.23105463599995, 38.06964417100005]. Footprint 157.8 m2,
dist 11.4 m, score 28.6, sources ['OpenStreetMap'],
name Pace. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (board), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.2 m, total 5.4 m. Split-level cabin; heights inferred from 1980 photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): long trace broken into two adjacent split levels: main board-and-batten gable volume (vertical battens, dark varied windows) and a lower, plan-stepped shed-roof level; doorways in both gable walls retained, east entry canopy enlarged on posts with attached wooden stair and rail; merged-long trace retained and still flagged unverified. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003219 Board and Batten Miners Cabin

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 22.4 m 'Pace' trace stretches the miners cabin into a long bar; two adjacent split levels and double-pitched plus shed roofs do not read, entry canopy/stair are tiny/detached.
footprintProblem: merged-long

## Assessment
Board-and-batten palette, varied windows and stovepipe present; proportions are the defect.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Verify identity of long trace; if retained, break massing into split-level gable+shed volumes with both gable doorways, canopy and stair attached.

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
Largest discrepancy: 22.4m Pace trace still long bar unverified.
footprintProblem: too-big

Assessment: Split-level gable+shed, both gable doors, canopy/stair attached.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
