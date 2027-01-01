---
nrhp_ref: '81000271'
name: Taylor County Courthouse
state: iowa
county: Taylor
city: Bedford
address: Court Ave.
gers_id: af2d9efb-8e1b-419d-a757-30868f6b01f0
status: finished
held_reason: null
footprint_problem: none
lon: -94.72012295
lat: 40.66843865
eave_height_m: 12.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000271
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 4.0, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.72012295
  lat: 40.66843865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000cc4c1f7013ae57c0c40199428c55444097c3938213ae57c0080c48b192554440e15f048d19ae57c0202004899255444017e98f7a19ae57c0dc15551a8c554440cc4c1f7013ae57c0c40199428c554440
  bbox: [-94.7203095, 40.6683381, -94.7199364, 40.6685392]
publishable: true
---

# 81000271 - Taylor County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **finished** (independent re-judge stage-5 PASS mean 3.50; see JUDGE.md). Nomination Text+Photos PDFs digitized, in cache, read/viewed; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

1892-93 Victorian/Richardsonian Romanesque courthouse, three stories on raised stone basement, red brick trimmed with rock-faced stone, large round-arched entrance portal with stubby engaged columns in niches below slab architrave/foliated frieze, excellently sited at end of major commercial street. Photo (north and east elevations, 1977): cross-gabled/hipped roof, paired tall arched windows in gabled projections, chimneys, central square white clock cupola with segmented dome and finial. SAH/Wikipedia corroborate twin conical turrets flanking entrance arch and large arched window above.

## Match decision

REASSIGNED: index top candidate 6ceec373-443c-4137-b801-885d0740e44d (73x40 m, 2105 m2, south commercial block) and second 82535e6e-7ffc-48bb-b75a-cb356bf119b4 (north commercial block) are both wrong-building merged blocks flanking the NRHP point in the street; neither is a 31x22 m courthouse. Places lookup for 405 Jefferson St gives 40.668331,-94.720303, ~175 m NW of the NRHP locator point; the OSM-sourced civic-subtype footprint af2d9efb-8e1b-419d-a757-30868f6b01f0 there is 31.5x21.7 m, matching the photographed courthouse massing. Coordinator must update index.yaml GERS/version/anchor to this reassignment. footprint_problem: none for the reassigned footprint. Anchor unverified (vertex-mean, never NRHP point).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 5, held pending re-judge (stage 4 = judge gate, no geometry).

## Palette / heights

Wall [0.52, 0.26, 0.2, 1] (baseColorFactor set, texture brick), roof [0.3, 0.29, 0.28, 1],
accent [0.18, 0.22, 0.26, 1]. Eave 12.5 m, total 24.0 m
(documented size / photo proportion).

## Gaps

- Secondary elevations regularised where nomination/photos are silent; no
  statue/spire/cupola added where none documented (silhouette checked).
- Independent judge 2026-12-31: HELD mean 3.20 (massing 3.0, openings 3.0, features 2.0, materials 4.0, footprint 4.0); footprint_problem: none. See JUDGE.md.

## Independent judge (2026-12-31, did not sculpt)

HELD mean 3.20; scores massing/openings/features/materials/footprint = 3.0/3.0/2.0/4.0/4.0; footprint_problem: none. Largest discrepancy: the clock tower. Photo shows a tall, narrow white tower rising well above the ridge with clock faces and a segmented dome/finial; model has a squat, oversized cream box (6.2x6.2 m, 13.2-19.0 m) capped by a dark pyramid, with token black clock discs — silhouette reads as a rooftop penthouse, not a courthouse tower. Cross-gabled roof is flattened to a broad hip with token red gablets; paired tall arched windows in gabled projections and the round-arched entrance portal with engaged columns are only weakly legible; twin turrets are token. Red brick, stone basement/bands and chimneys read well. Fix: Rebuild tower narrow/tall with legible clock faces, light segmented dome and finial; restore cross-gables over paired arched windows; enlarge entrance arch/columns and turrets. Full review in JUDGE.md.

## Stage-5 fix (held pending re-judge)

Stage-5 fix (2026-12-31, held pending re-judge): tower rebuilt narrow/tall (3.6x3.6 m to 20.6 m, cornice, light segmented dome to 23.4 m, finial to 24.0 m) with legible 1.9 m clock faces and regular arched tower windows; broad hip replaced by intersecting cross-gables (ridge 16.0 m) and pavilion/projection gables raised; twin turrets enlarged (r1.35, cones to 17.2 m); entrance arch enlarged to 3.2x5.4 m with engaged portal columns. Regular arched windows kept. Candidate = stage 5 (`rounds/stage-5.gltf`), render refreshed; status held, publishable false, awaiting independent re-judge. Judge scores above are the stage-3 scores, not re-scored.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

PASS mean 3.50 (prior stage-3 3.20); scores massing/openings/features/materials/footprint = 3.5/3.0/3.0/4.0/4.0; status `finished`, footprint_problem: `none`, publishable: true. Stage-5 fix addresses the stage-3 largest discrepancy: the tower is now narrow/tall (3.6x3.6 m to 20.6 m) with cornice, light segmented dome to 23.4 m, finial to 24.0 m and legible clock faces, cross-gables replace the broad hip, twin turrets and the round-arched entrance portal are enlarged, and regular paired arched windows, red brick, stone basement/bands and chimneys read against the 1977 north/east photo. Remaining largest discrepancy: the dome is still a faceted pyramid rather than the photo's bulbous segmented dome, clock faces read as black squares rather than white faces, and the dark cross-gabled roof mass is heavier than the photo's hipped/gabled roof with brick gable projections. Fix: Optional next improvement (not required for pass): bulbous segmented dome profile, white clock faces with dark rims/hands, soften turret prominence and roof darkness. Full review in JUDGE.md.
