---
nrhp_ref: 82003223
name: Burdick, E. E., House
state: nevada
county: nye
city: Tonopah
address: 248 Prospect St.
gers_id: afca835a-641a-4b9b-a35f-45696f62bf5c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23125565000001
lat: 38.065198550000005
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003223
anchor:
  lon: -117.23125565000001
  lat: 38.065198550000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cee90d52cb4e5dc0bb95ca8058084340911040c5cc4e5dc025e428e55a08434025f8f076ce4e5dc068695d595808434062d1be03cd4e5dc0fe1afff455084340cee90d52cb4e5dc0bb95ca8058084340
  bbox:
  - -117.2313516
  - 38.0651232
  - -117.2311597
  - 38.0652739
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

# 82003223 — Burdick, E. E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 single-story undressed irregular stone, square plan 35 ft to a side, single hipped roof with bellcast eaves, classical cornice with wood brackets, flat deck of pyramidal form demarcated by balustrade, two opposing hipped dormers front/rear, symmetrical plan/elevation, central doorway flanked by double-hung windows, hipped front porch almost full north facade enclosed with four-light casements (c.1907 rear photo viewed).

## Match decision

Nearest 12.9 m, 11.2x12.5 m vs documented 10.7 m square + porch - size-convergent assumptive.
Anchor = footprint ring vertex-mean (-117.23125565000001, 38.065198550000005),
never the NRHP point [-117.23113628799996, 38.065349119000075]. Footprint 140.4 m2,
dist 12.9 m, score 27.1, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.2 m. One story, truncated pyramid deck; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): enclosed hipped front porch as a distinct volume (four-light dark casements, central door, steps, porch eave band) in front of the inset main block; truncated-pyramid flat deck modelled as a slab with balustrade seated on all four deck edges (no floating rail); opposing hipped dormers retained. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003223 Burdick, E. E., House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Enclosed hipped front porch with four-light casements and central doorway are not legible; flat-deck balustrade renders as a floating antenna-like line.
footprintProblem: assumptive-size-convergent

## Assessment
Square stone plan, bellcast hip and dormers present; size-convergent trace.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Model enclosed porch volume/casements and central door, seat balustrade on the truncated-pyramid deck, keep opposing hipped dormers.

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
Largest discrepancy: Porch merges with main wall, size-convergent ML trace unverified.
footprintProblem: unsure-match

Assessment: Square stone hip, opposing dormers, enclosed porch casements/door, deck balustrade seated.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
