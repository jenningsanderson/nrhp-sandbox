---
nrhp_ref: 82003242
name: Shaw, Cal, Stone Row House
state: nevada
county: nye
city: Tonopah
address: Central St.
gers_id: 4bde0ffa-b1a2-40c8-bd29-a079b787fb85
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.22460166666667
lat: 38.062379166666666
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003242
anchor:
  lon: -117.22460166666667
  lat: 38.062379166666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000889d29745e4e5dc0d8d47954fc074340ffe7305f5e4e5dc001344a97fe07434093c9a99d614e5dc0240a2debfe0743405d6e30d4614e5dc045f30016f90743404c512e8d5f4e5dc0630cace3f80743400b62a06b5f4e5dc04948a46dfc074340889d29745e4e5dc0d8d47954fc074340
  bbox:
  - -117.224721
  - 38.062283
  - -117.22451
  - 38.062467
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003242 — Shaw, Cal, Stone Row House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 single-story hipped asphalt roof enclosed eaves/cornice moulding, rectangular 30ft Central St facade x 40ft deep, roof projects over front porch on four wood posts, cut/dressed stone front, uncut coursed stone chink/mortar side/rear, central door flanked two single-light double-hung, north wall two 2-over-2, concrete lintels, small rear additions (survey+photo front looking west viewed).

## Match decision

REASSIGNED: top 1166m2 merged block 71x23m rejected; chosen 281m2 at 21.6m still merged, documented 111m2 sub-volume centred, anchor unverified.
Anchor = footprint ring vertex-mean (-117.22460166666667, 38.062379166666666),
never the NRHP point [-117.22427279699997, 38.06251070700006]. Footprint 280.8 m2,
dist 21.6 m, score 18.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.8 m. 1 story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): four thicker porch posts with capitals under a deeper projecting porch roof/fascia, concrete lintels and sills making central door/flanking windows read symmetrically, stone foundation band; 281 m2 merged trace vs documented 111 m2 remains recorded/centred. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003242 Shaw, Cal, Stone Row House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: 281 m2 merged trace vs documented 111 m2; front porch on four wood posts and central door flanked by windows are thin/not legible.
footprintProblem: merged-oversize

## Assessment
Hipped roof and stone palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Record merged/centred status, strengthen porch posts/roof projection and front door/window symmetry, concrete lintels.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: four thicker porch posts with capitals under a deeper projecting porch roof/fascia, concrete lintels and sills making central door/flanking windows read symmetrically, stone foundation band; 281 m2 merged trace vs documented 111 m2 remains recorded/centred. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 281m2 merged vs 111m2 documented centred.
footprintProblem: too-big

Assessment: Porch 4 posts projecting roof, central door flanked windows lintels/sills foundation.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
