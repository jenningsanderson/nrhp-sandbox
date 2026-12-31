---
nrhp_ref: 82003240
name: Raycraft, Arthur, House
state: nevada
county: nye
city: Tonopah
address: Booker St.
gers_id: a69b20fd-4799-4188-8c33-cdfd96638a5a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.22487525
lat: 38.060664
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003240
anchor:
  lon: -117.22487525
  lat: 38.060664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000802a6edc624e5dc0315bb22ac20743404512bd8c624e5dc05aba826dc407434079ebfcdb654e5dc036b05582c5074340cc457c27664e5dc00d51853fc3074340802a6edc624e5dc0315bb22ac2074340
  bbox:
  - -117.224985
  - 38.060613
  - -117.224765
  - 38.060715
publishable: false
footprint_problem: unsure-match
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

# 82003240 — Raycraft, Arthur, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 single-story stone (coursed front only), rectangular ~30x45ft, hipped asphalt roof hipped dormers 3 slopes, pair Queen Anne turrets front ends: east domed 3 windows diamond-pane upper sash, opposing flat-roofed 3 tapered columns marking inset front porch, straight stair behind stepped wall, small frame rear shed (survey+photo facing south viewed).

## Match decision

REASSIGNED by size: nearest 77m2 thin 19.9x3.9m implausible; chosen 141m2 at 24.9m vs documented ~125m2.
Anchor = footprint ring vertex-mean (-117.22487525, 38.060664),
never the NRHP point [-117.22457017899995, 38.06046609100008]. Footprint 141.3 m2,
dist 24.9 m, score 15.1, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.8 m. 1 story+turrets; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): flat turret deck/fascia enlarged on three thicker tapered columns over a railed inset porch deck, stepped stair wall, east-slope hipped dormer completing three slopes, diamond/disc turret sash and flat-turret window. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003240 Raycraft, Arthur, House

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
Largest discrepancy: Flat-roofed opposing turret with three tapered columns marking the inset porch is weak versus the domed east turret; hipped dormers on three slopes incomplete.
footprintProblem: reassigned-assumptive

## Assessment
Domed turret, hipped roof and stone palette read; size reassignment documented.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Build flat turret/columns/porch and stepped stair wall, complete dormers, diamond-pane turret sash.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: flat turret deck/fascia enlarged on three thicker tapered columns over a railed inset porch deck, stepped stair wall, east-slope hipped dormer completing three slopes, diamond/disc turret sash and flat-turret window. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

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
Largest discrepancy: Plan stretched, reassigned 24.9m.
footprintProblem: unsure-match

Assessment: Domed + flat turrets tapered columns inset porch stepped wall, dormers 3 slopes diamond sash.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
