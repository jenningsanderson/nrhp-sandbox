---
nrhp_ref: '75000144'
name: Greensboro Depot
state: vermont
county: Orleans
city: Greensboro Bend
address: W side of Main St. at R.R. track jct.
gers_id: 12dbcd27-0854-4ffc-ae76-a297d5140f9c
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented-scale
  depot (13.4x6.7 m), smaller freighthouse, 9.1 m canopy gap, three-sided agent bay and platforms fix
  the stage-3 oversize composition with no massing regression, but openings/features remain generic: depot
  south elevation gets 2 doors + 2 windows vs documented end doors with infilled centre window and small
  square window, freighthouse has two loading doors north and windows south vs one large loading door
  on each of north and south, half-timbering is only gable verticals plus a frieze band (no wall-division
  timbering/trefoil detail as in photo 1), an undocumented freighthouse chimney is added and only one
  of the depot''s two chimneys modelled.'
lon: -72.26439241666667
lat: 44.546564775
eave_height_m: 3.9
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000144
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented-scale
    depot (13.4x6.7 m), smaller freighthouse, 9.1 m canopy gap, three-sided agent bay and platforms fix
    the stage-3 oversize composition with no massing regression, but openings/features remain generic:
    depot south elevation gets 2 doors + 2 windows vs documented end doors with infilled centre window
    and small square window, freighthouse has two loading doors north and windows south vs one large loading
    door on each of north and south, half-timbering is only gable verticals plus a frieze band (no wall-division
    timbering/trefoil detail as in photo 1), an undocumented freighthouse chimney is added and only one
    of the depot''s two chimneys modelled.'
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'merged/oversize: 48.7m footprint merges depot (22x44ft), freighthouse, connecting
  canopy and platform; modelled at documented building scale inside footprint'
sculpt: sculpt.py
anchor:
  lon: -72.26439241666667
  lat: 44.546564775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000778604e7e71052c03744cb70f24546400d778945e71052c005e2d0b6f545464011871167ea1052c0e105b6eff6454640f33f5475ea1052c08eab36a4f6454640588c5f1dec1052c0abd84e4af7454640ab73b10eec1052c093f2a496f7454640d841caf4f01052c05dbf057ef9454640de150b8df11052c05ecb7564f64546407bef1417ec1052c0a1dae044f4454640169dd1fbeb1052c04d94ced1f4454640c9eb1c5eeb1052c0dcf29194f4454640c9192f82eb1052c0361081d9f3454640778604e7e71052c03744cb70f2454640
  bbox:
  - -72.2647431
  - 44.5464612
  - -72.2641157
  - 44.5466764
publishable: false
---

# 75000144 — Greensboro Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no stage-4,
judge gate), `stage-5.gltf` (fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30, and
rendered with `pipeline/render_gltf_png.py` for a regression check against
the stage-3 render. Independent stage-3 judge: HELD, mean 3.00 (full
review in `JUDGE.md`). **Stage-5 awaiting independent re-judge — quality
verdict PENDING, no score claimed for stage 5.**

## Evidence (Section 7 read; nomination photos viewed)

- Rectangular wood depot 22x44ft on fieldstone foundation, flush siding, gable roof with substantial eaves on carved timber outriggers, standing-seam metal south slope.
- Paneled waiting-room doors in end bays north/south, three-sided agent bay centred north (trackside), trefoil frieze band under eaves, vertical-board gable infill with ornament.
- One-story freighthouse in line c.30ft west, clapboard, slate gable roof, large loading doors, connected by gabled canopy on timber posts. Photo 1 shows depot right, freighthouse left, canopy between.

## Match decision

Chosen 12dbcd27 score115 point-in-footprint name-sim 1.00; neighbours >39m rejected. Anchor = footprint ring vertex-mean (-72.26439241666667, 44.546564775), never the
NRHP point (-72.26437328999998, 44.54658087300004). Identity: confident (point-in-footprint, name-sim 1.00).
Footprint problem: merged/oversize: 48.7m footprint merges depot (22x44ft), freighthouse, connecting canopy and platform; modelled at documented building scale inside footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.9m/ridge 6.5m from 1-story depot photos; Overture height 7.2m corroborates.
5. Fix round (stage 5, addressing the stage-3 judge's largest discrepancy): depot shrunk to documented 22x44 ft (6.7x13.4 m) and freighthouse to a smaller 10.0x6.5 m block, centred in the merged footprint with the connecting canopy spanning the documented c.30 ft (9.1 m) gap; agent bay rebuilt three-sided with windows on all three faces; two windows in each gable end; two large freighthouse loading doors; loading platform along the freighthouse north elevation and trackside depot platform; half-timber gable verticals retained with the trefoil frieze band.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
