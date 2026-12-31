---
nrhp_ref: 82003227
name: Curtis, Uri B., House
state: nevada
county: nye
city: Tonopah
address: 169 Booker St.
gers_id: f2f9b6d9-3109-46dd-b052-85f0c0a16c44
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23324754545455
lat: 38.065329127272726
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003227
anchor:
  lon: -117.23324754545455
  lat: 38.065329127272726
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000b0ba1f01ed4e5dc0b7ed7bd45f084340923c7c3eef4e5dc052989c7f60084340687517cdef4e5dc012e9c8db5b084340a44ee559ee4e5dc0e9dfe46d5b084340c2508715ee4e5dc06b42ffa95d0843405d46fb69ed4e5dc0f49bd3765d0843407b319413ed4e5dc0cb50700c5c08434080780206ee4e5dc06058fe7c5b0843403fe83466ed4e5dc0d866bede58084340a6b915c2ea4e5dc02b5fe16e5a084340c94741a6eb4e5dc0f4812e2b5e084340b0ba1f01ed4e5dc0b7ed7bd45f084340
  bbox:
  - -117.2333863
  - 38.0652121
  - -117.2330785
  - 38.0654449
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003227 — Curtis, Uri B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 single-story stone, symmetrical massing over roughly U plan, Booker facade 75 ft, wings extend ~30 ft rear, deep central portico on classical columns over high stone basement, low frame wall + paired nine-light casements infill, side wooden stair entry, intersecting hip roof, central hipped dormer, dormers on both wings, bay window south wing, broad eaves, plain frieze, exposed rafter modillions, random ashlar walls, stone sills (1980 portico photo viewed).

## Match decision

Nearest 9.3 m assumptive, 382 m2/27x25.7 m bbox vs documented 22.9 m facade + wings - plausible U-plan envelope.
Anchor = footprint ring vertex-mean (-117.23324754545455, 38.065329127272726),
never the NRHP point [-117.23336771199996, 38.06552741400003]. Footprint 381.8 m2,
dist 9.3 m, score 30.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m. Single story over high basement; heights from portico photo, inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): rebuilt as U-plan within the envelope: front range plus two rear wings with courtyard notch, high stone basement under all ranges, intersecting hipped roofs, deep central portico on six classical columns over a raised deck with entablature, hipped portico roof, low infill wall and paired nine-light casements, central door and steps, central + wing dormers, south-wing bay window, eave modillions; splayed wing facades simplified to straight wings (labelled inference). Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003227 Curtis, Uri B., House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2/3/1/4/3 = 2.60
Verdict: HELD
Largest discrepancy: Deep central portico on classical columns over high stone basement — the identity feature — is absent; U-plan wings, splayed facades, bay window and dormers collapse to a plain box with tiny roof bumps.
footprintProblem: assumptive

## Assessment
Stone palette and footprint envelope plausible, but model does not read as this house.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Rebuild U-plan with wings, high basement, columned portico with infill casements, central/wing dormers and south bay window.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Columns/dormers/modillions faint, splayed wings straightened, envelope deep.
footprintProblem: unsure-match

Assessment: U-plan wings/courtyard, high basement, columned portico deck/infill casements, dormers/bay now.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
