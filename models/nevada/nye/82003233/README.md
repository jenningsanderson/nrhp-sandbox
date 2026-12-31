---
nrhp_ref: 82003233
name: Kendall, Zeb, House
state: nevada
county: nye
city: Tonopah
address: 159 University Ave.
gers_id: 407845ae-a309-4038-a95a-0039502c2e52
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.2353025
lat: 38.067958875
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003233
anchor:
  lon: -117.2353025
  lat: 38.067958875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b6e8ae36104f5dc0f85f9d19b30843409fa97c740f4f5dc088c4984fb1084340ab2cc02d0e4f5dc0e69887a7b2084340c36bf2ef0e4f5dc0c174b570b4084340b6e8ae36104f5dc0f85f9d19b3084340
  bbox:
  - -117.2353646
  - 38.0679111
  - -117.2352404
  - 38.0680066
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003233 — Kendall, Zeb, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 single-story frame/clapboard Neo-Colonial, rectangular plan, truncated hipped wood-shingle roof, bellcast eaves/moulded cornice, central hipped front dormer, inset corner entry porch on two fluted columns with low screened wall and concrete steps, oval-glazed entry door, diamond-pane top sash double-hung windows (survey form in Photos PDF + photo looking west viewed; Text PDF not digitized).

## Match decision

Nearest footprint 7.2m assumptive, 60m2.
Anchor = footprint ring vertex-mean (-117.2353025, 38.067958875),
never the NRHP point [-117.23515876999994, 38.067949930000054]. Footprint 59.8 m2,
dist 7.2 m, score 32.8, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.6 m. 1 story; eave/total from photo proportion, inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): inset corner porch detailed: larger fluted columns (flute strips, capitals, bases), screened low wall with slats and cap rail replacing the plain rail read, oval-glazed door (dark disc glazing), dark diamond-sash windows, hipped cap over central dormer; 60 m2 trace extent still flagged as possibly truncating the plan. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003233 Kendall, Zeb, House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Inset corner entry porch columns/screened wall and oval-glazed door are simplified; 60 m2 trace may truncate the rectangular plan.
footprintProblem: assumptive

## Assessment
Truncated hip, central hipped dormer and clapboard palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Detail fluted columns, screened low wall, steps and oval door glazing; verify trace extent.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Near-square 60m2 trace may truncate rectangular plan.
footprintProblem: too-small

Assessment: Truncated hip central dormer, inset corner porch fluted columns screened wall steps oval door.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
