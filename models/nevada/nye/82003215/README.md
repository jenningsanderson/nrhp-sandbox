---
nrhp_ref: 82003215
name: Bartlett, George A., House
state: nevada
county: nye
city: Tonopah
address: McQuillan and Booker Sts.
gers_id: 0444f31b-0989-46b7-a082-23d69e83ccc5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.230129475
lat: 38.06328875
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003215
anchor:
  lon: -117.230129475
  lat: 38.06328875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000019dc20a4b84e5dc035bd1f121908434041ae1e41bb4e5dc07a01518b1c0843402fcac749bc4e5dc004334ba71a084340f4a3e194b94e5dc01ef7521d1708434019dc20a4b84e5dc035bd1f1219084340
  bbox:
  - -117.2302422
  - 38.0632054
  - -117.2300196
  - 38.0633711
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

# 82003215 — Bartlett, George A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1907 two-and-a-half-story Eastern Shingle Style, sprawling asymmetrical plan, shingled walls, massive stone foundation/piers on sloping site, shingled hipped roof with two large intersecting gabled projections and three smaller gables, entrance under large second-story deck on two stone piers, paired/triplet multipanel casements, broad overhangs, exposed eaves, two large stone chimneys at opposing ends (photo c.1907 viewed).

## Match decision

Nearest footprint 19.9 m assumptive, 155 m2; second candidate 20.1 m nearly tied - anchor/match unverified.
Anchor = footprint ring vertex-mean (-117.230129475, 38.06328875),
never the NRHP point [-117.23011188399994, 38.06354257300006]. Footprint 155.5 m2,
dist 19.9 m, score 20.1, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (shingle), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.2 m. 2.5 stories on sloping stone base; heights from c.1907 photo proportion, inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): two unequal intersecting-gable front projections plus a third cross gable (asymmetrical massing, not a regular box), second-story deck slab attached to facade on two massive stone piers with front/side rails and entrance beneath, enlarged stone chimneys and 1.35 m stone foundation, dark paired/triplet casements; near-tie footprint still flagged unverified. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003215 Bartlett, George A., House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Sprawling asymmetrical Shingle massing is compressed to a regular box; second-story deck on two stone piers renders detached/floating, intersecting gables and massive stone chimneys/foundation are weak.
footprintProblem: assumptive-near-tie

## Assessment
Shingle palette present but c.1907 photo identity (deck, piers, gables) is largely missing.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Rebuild asymmetrical intersecting-gable volumes, attach deck to facade on two massive stone piers, enlarge stone chimneys/foundation, use paired/triplet casements; re-verify near-tie footprint.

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
Largest discrepancy: Massing still reads as a long regular box, stone and shingle tones merge, and the near-tie footprint (19.9 m vs 20.1 m candidate) remains unverified.
footprintProblem: unsure-match

Assessment: Two unequal intersecting-gable projections plus cross gable, attached second-story deck on two massive stone piers with rails, enlarged stone chimneys/foundation and dark paired/triplet casements now present.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
