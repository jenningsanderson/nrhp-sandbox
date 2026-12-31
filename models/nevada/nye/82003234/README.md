---
nrhp_ref: 82003234
name: Masterson, Dr. J. R., House
state: nevada
county: nye
city: Tonopah
address: Ohio Ave. and 2nd St.
gers_id: 1b63fe0a-ca30-4622-b198-3e6df8367283
overture_version: 4
status: finished
held_reason: null
lon: -117.2376785
lat: 38.06908850000001
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003234.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003234.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003234
anchor:
  lon: -117.2376785
  lat: 38.06908850000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c1711937354f5dc01a53b0c6d9084340fc5580ef364f5dc08bc6dadfd90843406dc9aa08374f5dc081b4ff01d608434032e54350354f5dc01041d5e8d5084340c1711937354f5dc01a53b0c6d9084340
  bbox:
  - -117.237734
  - 38.069028
  - -117.237623
  - 38.069149
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003234 — Masterson, Dr. J. R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1908 large 2.5-story stone/frame, square plan 35ft/side, steep truncated-pyramid roof (standing-seam metal over wood shingles), four large hipped dormers one per slope each one double-hung window, plastered stone walls, inset 2-story NE veranda enclosed c.1914/1923 with multi-light casements, smaller enclosed rear porch, exterior wood stairs, 1-over-1 double-hung windows (survey+photo oblique NW viewed).

## Match decision

Nearest 13.0m assumptive, 121m2 vs documented 114m2; alternatives 173/126m2 farther.
Anchor = footprint ring vertex-mean (-117.2376785, 38.06908850000001),
never the NRHP point [-117.23783247099999, 38.06923168900005]. Footprint 120.8 m2,
dist 13.0 m, score 27.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 11.0 m. 2.5 stories; heights photo-proportion inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): four large hipped dormers enlarged (2.05 m wide, one sash each, one per slope), inset two-story NE veranda rebuilt as glazed volume (dark multi-light casements both levels on front and side, corner post, floor band) instead of pale slabs, exterior wood stair with rail on the east side, smaller enclosed rear porch. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003234 Masterson, Dr. J. R., House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Four large hipped dormers are undersized and the inset two-story enclosed NE veranda reads as a pale slab; exterior stairs absent.
footprintProblem: assumptive

## Assessment
Steep truncated-pyramid metal roof and square 35 ft plan correct; plastered-stone/stucco palette acceptable.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Enlarge dormers (one sash each), glaze veranda levels with multi-light casements, add exterior stair.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Plaster/metal palette, trace size close unverified.
footprintProblem: unsure-match

Assessment: Steep truncated pyramid, 4 large hipped dormers, glazed 2-story veranda, exterior stair.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
