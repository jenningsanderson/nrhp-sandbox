---
nrhp_ref: '79000798'
name: Bethany Memorial Chapel
state: idaho
county: latah
city: Kendrick
address: Kendrick-Deary Hwy.
gers_id: b96805a7-a138-410c-97dc-a53e610a8ff1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.623705075
lat: 46.664191
eave_height_m: 4.6
total_height_m: 14.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000798
sculpt: sculpt.py
anchor:
  lon: -116.623705075
  lat: 46.664191
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a0168387e9275dc051d20d5e05554740b178a004ec275dc04bcd1e68055547402ef6a809ec275dc0db79d10d03554740e8f3f68ce9275dc0e17ec00303554740a0168387e9275dc051d20d5e05554740
  bbox:
  - -116.6237816
  - 46.6641545
  - -116.6236285
  - 46.6642275
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000798 — Bethany Memorial Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Frame Gothic Revival country church facing west, shiplap siding; outset central tower with open belfry, steeple and finial, Gothic-arched double doorway with ornate transom (plain flat modelled), round pinwheel window halfway up tower, gingerbread belfry openings; gabled nave four bays each with lancet window (plain tall sash), nave 24x36x14ft, small one-story gabled rear anteroom, tin main roof, shingled rear roof, rock foundation. Photos: front/side from northwest and from southwest showing rear section.

## Match decision

Only candidate near point (10.4m), 11.7x8.1m rectangle merging nave+tower+rear; documented nave 11.0x7.3m fits within, tower/rear modelled at documented size, footprint rectangle is wrong-shape for the outset tower. Chosen b96805a7-a138-410c-97dc-a53e610a8ff1 v4 score 29.6, dist 10.4 m,
area 92.1 m2. Anchor = footprint ring vertex-mean (-116.623705075, 46.664191),
never the NRHP point (-116.62374485099997, 46.66432161500006).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 4.6 m / total 14.85 m from nomination form, documented dimensions
and photo proportion. Wall [0.93, 0.92, 0.89, 1], roof [0.32, 0.3, 0.29, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Tall enclosed louvered belfry (four gothic openings, cornice, brackets) with steep narrow spire and finial replacing the squat open-post pyramid; white shiplap walls, light tin roof, lancet nave windows, pinwheel disc and gothic door. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.97, 0.96, 0.93, 1], roof [0.62, 0.64, 0.62, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 4.6 m / total 14.85 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 79000798 Bethany Memorial Chapel

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 3.5
- features: 2.5
- materials/color: 2.5
- footprint fit: 2.5
- mean: 2.80

## Verdict
HELD

## Largest discrepancy
Squat wide pyramid cap on open posts instead of tall enclosed louvered belfry with steep spire/finial; grey walls and dark roof vs white shiplap and light tin roof.

## footprintProblem
wrong-shape

Nave 4 lancet bays, pinwheel window, rear anteroom and outset tower placement read correctly.

## Independent re-judge (stage-5 candidate)

Tall enclosed louvered belfry with spire/finial, white shiplap, light tin roof, lancets and pinwheel disc now read well; spire is still pyramidal rather than steep/narrow and wrong-shape cap stands.

Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Rectangular footprint merges nave, outset tower and rear anteroom, so footprint fit is capped despite the improved church form
footprintProblem: wrong-shape
