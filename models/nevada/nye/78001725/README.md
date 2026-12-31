---
nrhp_ref: 78001725
name: Mizpah Hotel
state: nevada
county: nye
city: Tonopah
address: 100 Main St.
gers_id: c9779d2f-a526-447c-88a6-9aed128c5281
overture_version: 1
status: finished
held_reason: null
lon: -117.23062578333334
lat: 38.06835718333333
eave_height_m: 19.8
total_height_m: 21.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001725
anchor:
  lon: -117.23062578333334
  lat: 38.06835718333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000091dc50e7c04e5dc043082351c3084340f4a386dbc64e5dc06e652e15c0084340e84020e1c54e5dc0be9e54a0bb084340cdf79d70c04e5dc0bc64d295be08434097f848efc04e5dc0bb44f5d6c00843401bda006cc04e5dc026e1421ec108434091dc50e7c04e5dc043082351c3084340
  bbox:
  - -117.2308873
  - 38.0682259
  - -117.2304945
  - 38.0684606
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001725 — Mizpah Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Five-story hotel block ~65 ft high at Main/Brougher, reinforced concrete frame, brick/stone veneer, symmetrical facades 3 bays Main / 5 bays Brougher, paired/triplet upper windows, stone piers at first level, large metal cornice at top, lesser cornices at 1st/2nd levels, projecting frontispiece with large arch on Brougher facade, balcony balustrades at 2nd floor, large lighted roof sign (lettering not modelled).

## Match decision

Named Mizpah Hotel footprint, 17.0 m, score 48; second named footprint e1716d67 (27.5 m) is an overlapping duplicate source outline, rejected; Belvada e2795199 is the neighbouring hotel.
Anchor = footprint ring vertex-mean (-117.23062578333334, 38.06835718333333),
never the NRHP point [-117.23097065799999, 38.06812286400003]. Footprint 514.6 m2,
dist 17.0 m, score 48.0, sources ['OpenStreetMap'],
name Mizpah Hotel. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 19.8 m, total 21.2 m. 65 ft = 19.8 m to cornice per nomination; sign board to 21.2 m inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): projecting Brougher frontispiece with large dark arch, stone first-level piers front/rear, projecting 1st/2nd-level cornices, balcony deck with denser balustrade and side rails, dark paired/triplet sash (roof-dark glass, trim mullions) on all upper floors, framed roof-sign board (lettering still not modelled). Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 78001725 Mizpah Hotel

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/2/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Brougher frontispiece with large arch, stone first-level piers, balcony balustrades and projecting cornices are absent/faint; upper paired/triplet windows read pale and uniform, roof sign is a plain slab.
footprintProblem: assumptive

## Assessment
Five-story 65 ft massing, brick texture and 3/5-bay rhythm present; identity features are the gap.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add arched frontispiece, stone piers, 1st/2nd-level cornices and balcony rails, darken/contrast paired-triplet sash, frame the roof sign board.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Upper paired/triplet sash still read small/pale and uniform in render and roof sign is a framed slab with no lettering.
footprintProblem: none

Assessment: Five-story 65 ft brick block, 3/5-bay rhythm, projecting Brougher frontispiece with large arch, stone first-level piers, 1st/2nd-level cornices, balcony balustrade and framed roof-sign board now present.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
