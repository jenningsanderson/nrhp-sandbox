---
nrhp_ref: 263014
name: Churchill County Jail
state: nevada
county: churchill
city: Fallon
address: 10 W Williams Ave.
gers_id: 119953e0-d119-404d-bb56-baefab8dd5e6
overture_version: 2
status: finished
held_reason: null
lon: -118.77755456666667
lat: 39.475130633333336
eave_height_m: 6.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001546
anchor:
  lon: -118.77755456666667
  lat: 39.475130633333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000025ecdb49c4b15dc0edfa6074d4bc43403024cc59c4b15dc0b3507cc6cfbc4340fb9ddca5c3b15dc0a2139dc0cfbc4340ef7cf5a7c3b15dc0492af812cfbc4340207af76cc2b15dc04f2fe708cfbc43402063ee5ac2b15dc0e1c27064d4bc434025ecdb49c4b15dc0edfa6074d4bc4340
  bbox:
  - -118.7776093
  - 39.4750682
  - -118.7774875
  - 39.4752336
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001546 — Churchill County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Churchill County Jail (1906, Ben Leon), 10 W Williams Ave, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (exterior pp.1-2). Two-story granite stone jail, approx 46x28 ft, primary facade south, hipped roof flaring at eaves, composition shingle, stone walls ~20 in, porch cover on two square stone columns, south facade two large 39x71 in double-hung windows flanking door + two smaller above, barred/screened 29x118 in cell windows east (3) and west (2), stone lintels/sills, north facade no windows, east sheriff's door, one surviving chimney (of two), steel corner braces post-1954. Courthouse/municipal buildings adjacent are separate, NOT modelled.

## Match decision

Chosen 119953e0 (176 m2, 4.2 m, score 35.8, margin 5.9 over named Fallon Municipal Court 86279f04 rejected by name/use; Fallon Fire Department 2e98605d rejected by name). Footprint 10.5x18.3 m incl. south porch notch, larger than stated 46x28 ft cell block; model rooted in footprint extents, flagged oversize. Anchor unverified.
Anchor = footprint ring vertex-mean (-118.77755456666667, 39.475130633333336),
never the NRHP point [-118.77754489699998, 39.47503113400006]. Footprint 175.9 m2,
dist 4.2 m, score 35.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 8.2 m. Eave 6.4/ridge 8.2 m from Photo 1 proportion + two-story stone form; Overture height 5.19 m noted, below two-story eave, not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: oversize vs 46x28 ft block, eaves/columns/cell-window counts): main block shrunk inside the footprint to the documented 14.0x8.5 m, flared eave skirt added, open porch on two square stone columns, exactly 3 east + 2 west barred cell windows with stone lintels/sills and bars, extra west window removed, north wall blank, ashlar courses. Footprint itself remains flagged too-big. Regression: plan extents shrank, no new openings elsewhere. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 01001546 Churchill County Jail

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Footprint 176 m2/10.5x18.3 m is oversize vs stated 46x28 ft block; flared eaves, stone porch columns and barred cell-window counts (E3/W2, north blank) do not clearly read.
footprintProblem: too-big

## Assessment
Two-story granite/ashlar block, hipped roof, porch cover, tall cell windows, south door/windows and chimney present.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Re-root/shrink to documented block+porch, flare eaves, two square stone columns, exact cell-window counts and blank north wall, stone lintels/sills.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/3.5/4/3 = 3.70
Verdict: PASS
Largest discrepancy: Chosen footprint/slab (176 m2) remains oversize vs the documented 46x28 ft block, and the porch cover reads as a small hipped roof rather than the flat stone-column cover in Photos 1-2.
footprintProblem: too-big

Assessment: Main block shrunk inside the footprint to the documented 14.0x8.5 m, flared eave skirt, open porch on two square stone columns, exactly 3 east + 2 west barred cell windows with stone lintels/sills/bars, south door with flanking and upper windows, blank north wall, ashlar courses, chimney and corner braces all read. Granite/ashlar palette correct.
Regression/detail check vs stage-3: Openings regular and counts exact; no extra west window. Silhouette: hipped roof/chimney correct, no invented dormer/cupola.
