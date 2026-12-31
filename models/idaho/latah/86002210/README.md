---
nrhp_ref: '86002210'
name: Three-Room House
state: idaho
county: latah
city: Potlatch
address: 940 Cedar St.
gers_id: 73996f33-46ca-44d8-bb80-2bf6c82f0cbc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.898848875
lat: 46.9252818375
eave_height_m: 3.6
total_height_m: 6.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002210
sculpt: sculpt.py
anchor:
  lon: -116.898848875
  lat: 46.9252818375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000031653b3a89395dc052b5824b6c7647400848eaf387395dc0abb8cc446c764740022cf2eb87395dc0b58828266f764740ab68627083395dc06e94ab0e6f764740a54c6a6883395dc0786407f071764740156f096586395dc0849cf7ff71764740d3ad8d6786395dc019486128717647404facf82b89395dc090c07a377176474031653b3a89395dc052b5824b6c764740
  bbox:
  - -116.8990007
  - 46.9251791
  - -116.8986455
  - 46.925354
publishable: false
footprint_problem: too-big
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002210 — Three-Room House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story frame square 22x22ft bungalow, wood-shake gable overhang roof exposed rafters, faces east wooden east door, west door off-center, recessed open-post east porch one post, west porch enclosed, eight double-hung two-over-two windows two per side, painted shiplap. Photo from southeast: front gable, recessed porch, brick chimney.

## Match decision

Nearest west-of-Cedar footprint (house faces east to street) is a 27.0x19.3m merged outline, far larger than documented 6.7x6.7m house, too-big; east candidates rejected as across-street neighbours. House modelled at documented size at footprint's southeast/street edge, not overscaled. Chosen 73996f33-46ca-44d8-bb80-2bf6c82f0cbc v4 score 29.3, dist 10.7 m,
area 280.6 m2. Anchor = footprint ring vertex-mean (-116.898848875, 46.9252818375),
never the NRHP point (-116.89854608899998, 46.925197094000055).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.2 m / total 5.9 m from nomination form, documented dimensions
and photo proportion. Wall [0.7, 0.62, 0.48, 1], roof [0.4, 0.34, 0.26, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Light shiplap walls, two windows per side on every face including rear/west (openings offset proud from the house centre, not the merged-outline centroid), east open-post and enclosed west porches, panelized shake roof. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.92, 0.89, 0.8, 1], roof [0.45, 0.38, 0.29, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 3.6 m / total 6.35 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 86002210 Three-Room House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3
- materials/color: 2.5
- footprint fit: 2
- mean: 2.80

## Verdict
HELD

## Largest discrepancy
Merged 27.0x19.3 m/280.6 m2 outline vs documented 22x22 ft house caps footprint fit; dark brown walls/roof vs light shiplap, rear face blank despite documented two windows per side.

## footprintProblem
too-big

Square gabled bungalow, recessed east porch post and brick chimney present.

## Independent re-judge (stage-5 candidate)

Light shiplap, two windows per side on every face and both porches landed, fixing dark walls/blank rear; roof remains oversized brown and too-big cap stands.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged 27.0x19.3m outline is far larger than the documented 22x22ft house, capping footprint fit
footprintProblem: too-big
