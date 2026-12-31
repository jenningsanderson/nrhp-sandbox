---
nrhp_ref: '73000551'
name: Woodstock
state: delaware
county: new_castle
city: Wilmington
address: 102 Middleboro Rd.
gers_id: d1456d62-bcb2-4f5d-9dc8-0578d538f245
overture_version: 2
status: finished
lon: -75.58995079090909
lat: 39.72179082727273
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000551
anchor:
  lon: -75.58995079090909
  lat: 39.72179082727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006e371cf1bfe552c0487bcdbc66dc434060915f3fc4e552c00d7dc1b865dc43408498f0f0c3e552c07a9b487a62dc4340f5f7ad31c3e552c0514aad9c62dc4340908e6104c3e552c0aa0b789961dc4340734ddc85c1e552c0576941de61dc4340cd672f91c1e552c086014bae62dc4340e51fc720c1e552c027f911bf62dc4340e51fc720c1e552c015747b4963dc4340393b63a9bfe552c0260d7f9763dc43406e371cf1bfe552c0487bcdbc66dc4340
  bbox:
  - -75.590103
  - 39.7217285
  - -75.5898231
  - 39.7218853
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000551 — Woodstock

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate (verified by
`cmp` after final render fixes; stages regenerated from the same script).
Status held, pending independent judge. No Mapillary used; NPS photos sufficient.

## Match decision
Identity confidence: confident — exact Overture name + polygon-overlap 1.00 (dist 345.3 m is to the 156-acre park polygon point, not the house). Chosen GERS d1456d62-bcb2-4f5d-9dc8-0578d538f245 v2,
score 55.0, dist 345.3 m, area 285.6 m2,
Overture height 4.514749050140381, name 'Woodstock', evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Woodstock'"].
NRHP point [-75.5928545468724, 39.719508406103344] (never the anchor).
Anchor = footprint ring vertex-mean (-75.58995079090909, 39.72179082727273), unverified.

## Evidence
"The house is of brick, with a two-story east wing said to have been built in 1743, and a two-and-one-half-story wing to the west built in 1833" and "On the roof of the newer and taller wing is a 'widow's walk' surrounded by a balustrade" (Text Sec.7); Photos p.3 front view viewed.

## Model / stages
1. Massing: Deeper west/main block (eave 7.2, gable ridge 10.0, widow's-walk platform+balustrade) + shallower east wing (eave 5.6, ridge 8.2) + open front porch in the south footprint protrusion + side balcony; shuttered nine-over-nine-style windows, brick.
2. Openings/features: bays/doors/windows per Sec.7 + photos; unseen elevations follow documented rhythm.
3. Materials/refinement: palette/texture, cornices/bands, chimneys/dormers/portico details as documented; render checked, obvious errors fixed (porch/roof/bracket fixes before stage-3 was saved).

Heights: eave 7.2 m, total 11.0 m (see sculpt.py SPEC note).

## Uncertainties
Porch/shed split in south protrusion and balcony placement inferred from Photo p.3; unseen north/east bays follow rhythm; anchor unverified.

## Stage 5 fix (NF7)
Front bay rhythm/porch per Photo p.3: taller west block now 3 upper bays (door centred below middle bay, 2 ground windows flanking), lower east wing 2 bays both floors; broad shed porch replaced by small central portico (3.3x2.5 m) with balcony rail above, low terrace retained in the south footprint protrusion; side balcony moved from block junction to east end with posts; shutters light (trim) both floors; north rhythm split 3+2 per block with heights capped by each eave. Rendered and viewed; candidate = rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge NJ9 — 73000551 Woodstock (separate critical judge, did not sculpt)

Final scores: 3.5/2.5/3.0/3.5/3.5 = 3.2
Verdict: HELD
Largest discrepancy: Front bay rhythm and porch are wrong — model gives the taller west block five upper bays behind a broad shed porch, while Photo p.3 shows three upper bays, a small central portico with balcony rail, and two upper bays on the lower east wing (model: three).
footprintProblem: none

Justification: Massing/roof 3.5 — two gabled brick blocks at the documented relative heights (2.5-storey west, 2-storey east) with widow's walk and chimneys read correctly in render, but the broad south shed porch changes the front silhouette. Openings/bays 2.5 — regular windows, yet front counts (5+3 upper) contradict the photo (3+2), and the five-bay north rhythm is invented across both blocks. Features 3.0 — widow's walk/balustrade present; side balcony is placed at the block junction rather than as the photo's end side porch, and the central portico is lost in the shed porch. Materials/color 3.5 — red brick and dark roof correct; dark shutters contradict the photo's light shutters. Footprint fit 3.5 — model fills the named footprint including south protrusion; porch/shed split within it is inferred.
Identity confidence: confident — exact Overture name "Woodstock" with polygon-overlap 1.00; the 345 m distance is to the park-polygon point, not the house. Evidence: cached Text Sec.7 and Photos (house front p.3; p.1 is a park pavilion, not the house); candidate rendered to judge-scratch-NJ9/73000551-render.png and viewed.

## Re-judge NR7 — 73000551 Woodstock (separate judge, did not sculpt/fix; stage-5)
Re-judge scores: 4.0/4.0/3.5/4.0/3.5 = 3.8
Verdict: PASS
Largest discrepancy: Side balcony sits on the lower east wing's front, whereas Photo p.3 shows the balustraded side porch at the outer end of the taller block; the low terrace slab in the south protrusion is also oversized/plain.
footprintProblem: none

Justification: Stage-5 fix verified in sculpt.py and render (judge-scratch-NR7/73000551-render.png, candidate = stage-5 by cmp): broad shed porch gone, replaced by small central portico with columns and balcony rail; front rhythm now 3 upper bays on taller west block with door centred below middle bay and 2 flanking ground windows, 2 bays both floors on lower east wing, matching Photo p.3; north rhythm split 3+2 per block capped by each eave — no regularity regression, windows remain regular shuttered rectangles. Massing/roof 4.0 — two gabled blocks at documented relative heights, widow's walk with balustrade and chimneys read correctly. Openings/bays 4.0 — counts now correct front and inferred north; unseen elevations follow rhythm. Features 3.5 — portico/rail, widow's walk and light shutters present; side-balcony placement still off as above. Materials/color 4.0 — palette scored in sculpt.py: WALL brick [0.48,0.26,0.20] TEXTURE brick, dark roof, trim (light) shutters both floors; beige walls in flat render ignored per brief. Footprint fit 3.5 — fills named footprint incl. south protrusion; terrace/porch split within it inferred. Identity: confident — exact Overture name "Woodstock", polygon-overlap 1.00.
