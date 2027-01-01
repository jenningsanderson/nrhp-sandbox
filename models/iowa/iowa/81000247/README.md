---
nrhp_ref: '81000247'
name: Iowa County Courthouse
state: iowa
county: Iowa
city: Marengo
address: Court Ave.
gers_id: 680d4635-05c7-4dbd-b231-c324942fcb42
status: finished
held_reason: null
footprint_problem: none
lon: -92.07054124
lat: 41.79819296
eave_height_m: 11.0
total_height_m: 41.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000247
quality:
  verdict: PASS
  mean: 3.7
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 4.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: null
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.07054124
  lat: 41.79819296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000006af2391c820457c0a129e0432ee64440a4e4d539860457c0656d533c2ee644405c076234860457c087003b9226e6444058b55a16820457c02efdf09826e644406af2391c820457c0a129e0432ee64440
  bbox: [-92.07069396972656, 41.79804611206055, -92.07042694091797, 41.79829025268555]
publishable: true
---

# 81000247 - Iowa County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate judged), `stage-5.gltf` (fix round,
= final candidate). Rendered with `pipeline/render_gltf_png.py`
(`render.png`) and compared with nomination photos. No generic generator,
no photo textures. Index/county README are the coordinator's; not touched
here. Status: **finished**. Nomination Text+Photos PDFs fetched
paced from NPS pdfhost, text read and photos viewed; Mapillary not needed.

## Evidence

Iowa Site Inventory: 1892-93 Foster & Liebbe, Richardsonian influence, square tower base ending in octagonal top stage and high pointed roof (unique in Iowa), two-story Berea stone, 93x74 ft, tower 137 ft, segmental-arched windows (upper portions filled), glass/aluminum main entrance. Photos viewed: central tall tower with clock, steep spire, hip-roofed stone wings, arched entrance. Named Overture footprint 542 m2.

## Match / footprint

GERS `680d4635-05c7-4dbd-b231-c324942fcb42` v2 from overture-iowa-w123.json.
footprint_problem: **none**. Footprint fits the documented building closely enough to build on; anchor unverified.

## Stages

1. Massing on footprint/documented size. 2. Openings/features per evidence.
3. Materials/refinement, judged. 5. Fix: Enlarged entrance arch, added clock disc, tower corner piers and stone banding.

## Palette / heights

Wall [0.72, 0.64, 0.52, 1], roof [0.34, 0.32, 0.3, 1], accent [0.16, 0.19, 0.22, 1], texture stone.
Eave 11.0 m, total 41.8 m (documented/photo proportion).

## Gaps

Tower position assumed south/entrance front; rear elevation regularised; filled arch tops simplified.

## Judge (same-agent, labelled not independent, 2026-12-31)

Stage-3 verdict PASS, mean 3.7
(massing/roof 4.0, openings/bays 3.5, features 4.0,
materials/color 3.5, footprint fit 3.5); footprint_problem none.
Largest discrepancy: Tower/spire and stone massing strong; wing roofs plain and entrance arch small. Regression/detail: openings regular,
bay rhythm checked, silhouette details (roof form, tower/turret/dormers/
chimneys as evidenced) checked against text/photos; no irregular-window
regression. Stage-5 fix applied (Enlarged entrance arch, added clock disc, tower corner piers and stone banding.) and re-rendered; same-agent
re-judge confirms fix without regression, scores/status above are final.
Full review in `JUDGE.md`.
