---
nrhp_ref: '81000262'
name: Page County Courthouse
state: iowa
county: Page
city: Clarinda
address: Main St.
gers_id: 8db2765c-e57f-4108-8b8b-b11c596c33ff
status: finished
held_reason: ""
footprint_problem: none
lon: -95.03715714
lat: 40.73875232
eave_height_m: 11.5
total_height_m: 14.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000262
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: ""
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.03715714
  lat: 40.73875232
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000110000003a56ce8360c257c007623486945e4440bc5cc47762c257c073a25d85945e4440f1fc587762c257c0d9b5bddd925e44400e6cf01964c257c044f6e6dc925e4440440c851964c257c0d624d3fc8c5e4440a431ff8d62c257c0d624d3fc8c5e4440d9d1938d62c257c0bf8c182c8b5e4440871e8c3361c257c0bf8c182c8b5e44404649a35d60c257c0bf8c182c8b5e4440647cf3765fc257c0bf8c182c8b5e4440647cf3765fc257c005d781188d5e4440f36789df5ec257c005d781188d5e444083b2dfc95dc257c005d781188d5e44404d124bca5dc257c044f6e6dc925e4440b76345685fc257c044f6e6dc925e444082c3b0685fc257c007623486945e44403a56ce8360c257c007623486945e4440
  bbox: [-95.0373611, 40.7386208, -95.0369720, 40.7389107]
publishable: true
---

# 81000262 - Page County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/description. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here. Status: **finished, PASS (independent re-judge stage 5, mean 3.50)** (stage-5 fix applied). Nomination Text+Photos PDFs fetched cache-first from NPS
pdfhost (paced, sequential) into the shared Iowa nps-cache and read/viewed,
except where noted not digitized.

## Evidence

1885-87, William Foster architect; brick, eclectic Gothic Revival/Italianate; wide lenticular frieze with corbelling below bracketed eaves, medallions on corner pilasters, heavily medieval entrance porches with thick columns/short capitals; varied windows -- rectilinear, triangular, segmental and round-arched with slightly pointed hoods; 1.5-storey NE addition with blocked openings; clock tower removed after 1922. Photo (1977, south and west elevations): pedimented south centre, arched upper windows, entrance stairs, low rooftop monitor, no clock spire.

## Match decision

**Reassigned**: index match `e569cf48` (654.4 m2 OSM, 6.0 m from NRHP point) rejected -- south of the square, not the courthouse. Chosen `8db2765c` named Page County Courthouse (826.5 m2, OSM, centroid ~241 m north of NRHP point): cruciform outline on Courthouse Square, Main St. between 15th/17th, main block + north centre projection + south entrance projection. **footprintProblem: none**; sculptor footprint-fit estimate 3.5/5. Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py` docstring).
2. Openings/features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette wall [0.52, 0.3, 0.22, 1],
   roof [0.32, 0.3, 0.28, 1], accent [0.16, 0.19, 0.23, 1], texture brick. Eave
   11.5 m, total 14.45 m. Candidate was stage 3, HELD (independent judge mean 2.75/5).
4. Judge gate (stage 4, JUDGE.md): HELD below pass bar.
5. Stage-5 fix addressing the judge's largest discrepancy: south porch made heavily medieval: columns thickened (r=0.60 m) on heavy pedestals with short block capitals, side arches, corbelled entablature and stepped cap; wide lenticular frieze strengthened with a corbel table and bracketed eaves completed on all elevations; corner-pilaster medallions added as discs on south/west faces; window hoods varied (gothic/round-arch/rectilinear by elevation) and NE-addition blocked openings added. Clock tower still absent (removed after 1922), low monitor only.
   Candidate = stage 5, PASS (independent re-judge stage 5, mean 3.50); no new scores
   claimed. Sculpt.py cleaned to a no-argument final-model script (no stage
   parameter); verified `rm candidate.gltf && uv run python sculpt.py`
   rewrites a candidate identical to `rounds/stage-5.gltf`, re-rendered
   to `render.png`.

## Gaps

- North/east elevations not in photo, regularised; NE addition height/form estimated; monitor is post-tower remnant as photographed.
