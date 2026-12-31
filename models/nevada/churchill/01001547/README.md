---
nrhp_ref: 263015
name: Hazen Store
state: nevada
county: churchill
city: Hazen
address: 600 Reno Highway
gers_id: 49918eae-4839-4eab-8739-631f75e54185
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.043740275
lat: 39.566654
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001547.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001547.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001547
anchor:
  lon: -119.043740275
  lat: 39.566654
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000979cc9edcdc25dc0d8eec3e688c8434008cbd8d0cdc25dc0bb2308fc86c84340d305065acbc25dc0f036ca5587c843402d376277cbc25dc00d02864089c84340979cc9edcdc25dc0d8eec3e688c84340
  bbox:
  - -119.0438189
  - 39.5666194
  - -119.0436616
  - 39.5666886
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001547 — Hazen Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Hazen Store (ca.1904, moved 1944-48), 600 Reno Highway, Hazen. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed. Stucco-over-frame vernacular store: rectangular gable-roofed main section, three-tiered false front with small central window, wide canopy on two brick posts over entrance+gas pumps, perpendicular neon sign 'HAZEN MARKET GROCERY' (lettering not modelled), north rear addition hipped-to-shed (living/kitchen), east shed restroom addition with small gabled signal-house-like structure atop, corrugated metal roofs, west dormer, brick chimney east roof, fixed front windows, double-hung elsewhere. Bunkhouse and garage are separate contributing buildings, NOT modelled.

## Match decision

FLAGGED reassignment/identity concern: no candidate score>=34 or <=25 m; chosen 49918eae (85 m2, 29.4 m NE, score 10.6, ML only) as nearest footprint, main-gable-section fragment only (additions/canopy not in footprint); all other candidates 261 m+ SW rejected as townsite buildings. Anchor unverified; identity provisional.
Anchor = footprint ring vertex-mean (-119.043740275, 39.566654),
never the NRHP point [-119.04412292699999, 39.56650979300008]. Footprint 84.6 m2,
dist 29.4 m, score 10.6, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.0 m. Eave 3.6/false-front+sign 6.0 m from Photos 1-2 proportion (canopy, door, truck); Overture height 1.3 m rejected as ML error.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: provisional fragment identity, three-tier false front not reading, oversized canopy/sign/dormer): false front rebuilt as three stepped tiers with cornices and central window, slim square brick canopy posts + edge band, perpendicular sign shrunk, dormer argument bug fixed (height 8.6->6.1 m), signal-house shrunk with window, rear porch cover. Identity remains provisional/unsure-match; no re-match made without evidence. Regression: openings regular. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 01001547 Hazen Store

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Identity provisional: nearest ML fragment 29.4 m away (score 10.6) covers main section only; three-tier false front does not read and canopy posts/sign slab/dormer are oversized.
footprintProblem: unsure-match

## Assessment
Gabled stucco store, canopy, chimney, rear/east additions and regular windows present; corrugated roof palette plausible.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Verify footprint identity or flag no-model/unsure; rebuild tiered false front+central window, slim canopy brick posts, perpendicular sign, shed/signal-house additions.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Identity remains provisional: nearest ML fragment 29.4 m away (score 10.6) covers the main section only, while canopy/additions project beyond it; rear living addition is merged into the main block rather than a distinct hipped-to-shed mass.
footprintProblem: unsure-match

Assessment: Three-tier false front with cornices and central window now reads, slim square brick canopy posts with edge band, smaller perpendicular sign, dormer height corrected 8.6 to 6.08 m, east shed with smaller signal-house and window, rear porch cover, chimney and regular fixed/double-hung windows present. Stucco/corrugated-metal palette plausible vs Photos 1-3.
Regression/detail check vs stage-3: Openings regular; sign/dormer silhouettes no longer oversized slabs/towers. No regression vs stage 3.
