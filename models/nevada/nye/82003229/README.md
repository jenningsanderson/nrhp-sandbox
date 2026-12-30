---
nrhp_ref: 82003229
name: Dunham, Samuel C., House
state: nevada
county: nye
city: Tonopah
address: Belmont Ave.
gers_id: b4eee759-72cb-47e3-8054-7c12cb0c0b37
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.224604
lat: 38.066853333333334
eave_height_m: 3.7
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003229
anchor:
  lon: -117.224604
  lat: 38.066853333333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000635fb2f1604e5dc0fe277ff78e08434034f5ba45604e5dc07b4963b48e084340b7d3d688604e5dc029232e008d08434094313ecc5e4e5dc0b2f2cb608c084340a6b6d4415e4e5dc039268bfb8f084340f8c264aa604e5dc0333509de90084340635fb2f1604e5dc0fe277ff78e084340
  bbox:
  - -117.224667
  - 38.066784
  - -117.224503
  - 38.066921
publishable: false
footprint_problem: unsure-match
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

# 82003229 — Dunham, Samuel C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Single-story frame, irregular asymmetrical plan, envelope ~35x50 ft, Eastern Shingle/Neo-Colonial, shingled skirted walls, major pyramidal roof extending to enclose front veranda on six truncated shingled columns curving at SE corner, offset main facade, multipanel door with top/side lights, west bay window with tripart hipped roof, finials on bay and main roofs, rear hipped roof, massive stone chimney through west eave, enclosed rear west porch, multipane sash (c.1906 photo viewed).

## Match decision

REASSIGNED by size/form: top f503da28 18.7x5.1 m sliver and 4503edab 287 m2 rejected; chosen b4eee759 144 m2 irregular, 28.4 m, vs documented 163 m2 envelope - flagged.
Anchor = footprint ring vertex-mean (-117.224604, 38.066853333333334),
never the NRHP point [-117.22455681199995, 38.066529012000046]. Footprint 144.2 m2,
dist 28.4 m, score 11.6, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (shingle), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.7 m, total 6.6 m. One story pyramidal + veranda; heights from c.1906 photo, inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): major pyramid extended to enclose the front veranda, enclosing veranda walls removed: open deck on six truncated shingled columns (r=0.36, capitals) with the SE corner columns following a curve, veranda rail, door sidelights, west bay window glazed on three faces under its tripart hip, finials on bay and main roofs; reassigned trace still flagged. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003229 Dunham, Samuel C., House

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
Largest discrepancy: Major pyramidal roof enclosing a front veranda on six truncated shingled columns curving at the SE corner is absent; west bay window/finials weak.
footprintProblem: reassigned-assumptive

## Assessment
Stone chimney through west eave and shingle palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add veranda columns/curved corner under the pyramid, tripart-hipped bay window and finials; verify reassigned trace.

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
Largest discrepancy: Veranda/bay faint, reassigned trace 28m.
footprintProblem: unsure-match

Assessment: Pyramid over open veranda 6 truncated columns curved SE, bay tripart hip finials, stone chimney.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
