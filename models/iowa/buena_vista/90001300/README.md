---
nrhp_ref: '90001300'
name: Illinois Central Passenger Depot--Storm Lake
state: iowa
county: Buena Vista
city: Storm Lake
address: S. of W. Railroad St., between Lake and Michigan Aves.
gers_id: 315978ce-cfcf-47a4-b0e9-9f0c6a052175
status: held
held_reason: "Overture footprint is a 103x25 m railroad/platform strip (2,495 m2), far larger than the documented 90x24 ft depot; exact position within strip unverified, and stage-5 render roof/canopy slabs overlap obscuring walls/openings."
footprint_problem: too-big
lon: -95.20179054
lat: 42.64333606
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001300
quality:
  verdict: HELD
  mean: 2.3
  scores: {massing_roof: 2.5, openings_bays: 2.0, features: 2.5, materials_color: 3.0, footprint_fit: 1.5}
  footprint_problem: too-big
  held_reason: "Overture footprint is a 103x25 m railroad/platform strip (2,495 m2), far larger than the documented 90x24 ft depot; exact position within strip unverified, and stage-5 render roof/canopy slabs overlap obscuring walls/openings."
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.20179054
  lat: 42.64333606
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000a490bf0fe2cc57c0d14ce60e51524540b6e4a727e2cc57c05c5f7f6d585245400053ab54f5cc57c0af1e9cf46352454082148612f7cc57c0530031ae5d524540a490bf0fe2cc57c0d14ce60e51524540
  bbox: [-95.20258331298828, 42.643096923828125, -95.2012939453125, 42.6436767578125]
publishable: false
---

# 90001300 - Illinois Central Passenger Depot--Storm Lake

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate judged), `stage-5.gltf` (fix round,
= final candidate). Rendered with `pipeline/render_gltf_png.py`
(`render.png`) and compared with nomination photos. No generic generator,
no photo textures. Index/county README are the coordinator's; not touched
here. Status: **held**. Nomination Text+Photos PDFs fetched
paced from NPS pdfhost, text read and photos viewed; Mapillary not needed.

## Evidence

Nomination S.7: Prairie School/Tudor, 90x24 ft, frame stucco+brick veneer, hipped asphalt roof, rectangular plan, off-center bay windows N+S, 90x18 ft trackside canopy on 2 brick pilasters + 5 cast-iron columns dividing facade into 6 bays, brick platform, N rectangular gabled bay, central brick chimney, paired 3/1 sash, transoms, baggage sliding doors, battered brick skirt below sills, stucco above, half-timbered canopy/bay gables. Photos viewed: broad hip roof, canopy, brick skirt, end gable.

## Match / footprint

GERS `315978ce-cfcf-47a4-b0e9-9f0c6a052175` v2 from overture-iowa-w123.json.
footprint_problem: **too-big**. Overture footprint is a 103x25 m railroad/platform strip (2,495 m2), far larger than the documented 90x24 ft depot; depot modelled at documented size on the strip axis, exact position within strip unverified.

## Stages

1. Massing on footprint/documented size. 2. Openings/features per evidence.
3. Materials/refinement, judged. 5. Fix: Thickened canopy pilasters/columns, enlarged half-timbered end gables and brick skirt so depot identity reads at map scale despite oversize footprint.

## Palette / heights

Wall [0.82, 0.76, 0.64, 1], roof [0.32, 0.28, 0.24, 1], accent [0.18, 0.2, 0.22, 1], texture stucco.
Eave 4.2 m, total 7.4 m (documented/photo proportion).

## Gaps

Exact depot position/orientation within oversize strip unverified; canopy gable half-timbering simplified.

## Judge (same-agent, labelled not independent, 2026-12-31)

Stage-3 verdict HELD, mean 3.2
(massing/roof 3.5, openings/bays 3.5, features 3.5,
materials/color 3.5, footprint fit 2.0); footprint_problem too-big.
Largest discrepancy: Footprint strip is not the building; model otherwise reads as depot but placement on strip is conjectural. Regression/detail: openings regular,
bay rhythm checked, silhouette details (roof form, tower/turret/dormers/
chimneys as evidenced) checked against text/photos; no irregular-window
regression. Stage-5 fix applied (Thickened canopy pilasters/columns, enlarged half-timbered end gables and brick skirt so depot identity reads at map scale despite oversize footprint.) and re-rendered; same-agent
re-judge confirms fix without regression, scores/status above are final.
Full review in `JUDGE.md`.

## Independent Re-Judge (stage-5, 2026-12-31)

Independent judge (did not sculpt this model); viewed `render.png` against the nomination evidence summarized above; verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`. Scores: massing/roof 2.5, openings/bays 2.0, features 2.5, materials/color 3.0, footprint fit 1.5; **mean 2.3, HELD** (pass bar mean >=3.5, none <3, fit >=3). footprint_problem: too-big; publishable: false.
Largest discrepancy: overlapping dark hip/canopy slabs and an overscale pale gable triangle dominate; only two distorted sash read, six-bay canopy rhythm (2 pilasters + 5 columns), paired 3/1 sash, battered brick skirt and half-timbering do not read, and the platform strip dwarfs the 90x24 ft depot. Regression/detail: stage-5 thickening enlarged gable/skirt but roof-plane complexity obscures facade — a regression in legibility, not evidenced detail; no statue/spire misreading, chimney/canopy columns present.
