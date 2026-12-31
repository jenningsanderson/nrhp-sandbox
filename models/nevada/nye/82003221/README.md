---
nrhp_ref: 82003221
name: Brokers Exchange
state: nevada
county: nye
city: Tonopah
address: 209--251 Brougher
gers_id: 2c1f86d7-9b6e-48a9-a9d4-22fa5dc07df9
overture_version: 2
status: finished
held_reason: null
lon: -117.23176174999999
lat: 38.06805193333333
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003221
anchor:
  lon: -117.23176174999999
  lat: 38.06805193333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000029475c5bd34e5dc062c8a0c9b408434070664f5dd44e5dc04241295ab9084340aa8c3512d74e5dc00dbed5dfb7084340034b64d5d64e5dc031c802cbb6084340b63d8befd54e5dc087904eb8b2084340174f988bd34e5dc080290307b408434029475c5bd34e5dc062c8a0c9b4084340
  bbox:
  - -117.2318769
  - 38.0679541
  - -117.2316502
  - 38.0681565
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003221 — Brokers Exchange

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1905 coursed-ashlar commercial at NW corner Brougher/St Patrick, originally two stories, remodelled 1919 after fire removed upper floor to single story, four storefront bays on Brougher separated by decorative cast-iron columns (encased in wood), doorway in one bay, three-part plate glass in others, prism-glass toplights covered, four original St Patrick openings (two filled with cut stone), splayed corner entry with paired doors/transom, cast-plaster Gothic/floral frieze along parapet (c.1906 two-story photo viewed; modelled as 1919 single-story form).

## Match decision

Nearest 9.7 m assumptive after Bass reassigned to its named footprint; 281 m2 corner footprint.
Anchor = footprint ring vertex-mean (-117.23176174999999, 38.06805193333333),
never the NRHP point [-117.23159994499997, 38.06792169700003]. Footprint 281.5 m2,
dist 9.7 m, score 30.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 5.1 m. Single-story 1919 form; parapet height inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): projecting cast-plaster frieze band with dentil blocks along the parapet, splayed corner volume with paired doors/transom on the diagonal, two St Patrick-side openings shown filled in wall/cut-stone material distinct from the dark open bay (side assignment inferred), dark plate-glass storefront bays. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003221 Brokers Exchange

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Cast-plaster Gothic/floral parapet frieze and splayed corner entry with paired doors are absent; St Patrick filled openings not distinguished.
footprintProblem: assumptive

## Assessment
1919 single-story form and four Brougher storefront bays with columns read well.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add frieze band, splay the corner with paired doors/transom, mark two filled St Patrick openings in cut stone.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Gothic/floral pattern not modelled.
footprintProblem: unsure-match

Assessment: Single-story ashlar, 4 storefront bays columns, frieze dentil band, splayed corner paired doors, filled openings.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
