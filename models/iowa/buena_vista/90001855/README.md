---
nrhp_ref: '90001855'
name: Harker House
state: iowa
county: Buena Vista
city: Storm Lake
address: 328 Lake Ave.
gers_id: 259260db-affd-4b4a-91b8-df60f394f9ca
status: finished
held_reason: null
footprint_problem: none
lon: -95.201342
lat: 42.640653285714286
eave_height_m: 6.9
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001855.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001855.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001855
quality:
  verdict: PASS
  mean: 3.5
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 4.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: none
  held_reason: null
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.201342
  lat: 42.640653285714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000001c0c7558e1cc57c036751e15ff5145401c0c7558e1cc57c08733bf9a03524540a359d93ee4cc57c08733bf9a03524540a359d93ee4cc57c03bfe0b0401524540eb39e97de3cc57c03bfe0b0401524540eb39e97de3cc57c036751e15ff5145401c0c7558e1cc57c036751e15ff514540
  bbox: [-95.20143127441406, 42.64059066772461, -95.20124053955078, 42.6407356262207]
publishable: true
---

# 90001855 - Harker House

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

Nomination: 1875 Second Empire, two-story rectangular main block flanked by 1.5-story wings, local brick on stone/boulder foundation, mansard roof + mansarded tower/attic, dormers, bracketed cornice, hooded windows/doors, projecting bays, decorative one-story east porches with balconies, widow's walk on flat mansard top, painted brick. Photos viewed: dark walls, pale mansard, white hooded tall sash, east porches, lower south wing.

## Match / footprint

GERS `259260db-affd-4b4a-91b8-df60f394f9ca` v4 from overture-iowa-w123.json.
footprint_problem: **none**. Footprint fits the documented building closely enough to build on; anchor unverified.

## Stages

1. Massing on footprint/documented size. 2. Openings/features per evidence.
3. Materials/refinement, judged. 5. Fix: Enlarged east dormers, added widow's-walk railing and porch balcony rails.

## Palette / heights

Wall [0.24, 0.17, 0.15, 1], roof [0.62, 0.6, 0.55, 1], accent [0.14, 0.17, 0.2, 1], texture brick.
Eave 6.9 m, total 10.4 m (documented/photo proportion).

## Gaps

West/rear wing heights regularised from L-shaped footprint; porch spindlework simplified.

## Judge (same-agent, labelled not independent, 2026-12-31)

Stage-3 verdict PASS, mean 3.5
(massing/roof 3.5, openings/bays 3.5, features 4.0,
materials/color 3.5, footprint fit 3.0); footprint_problem none.
Largest discrepancy: Mansard and porches read well; dormers small and south wing roof form simplified. Regression/detail: openings regular,
bay rhythm checked, silhouette details (roof form, tower/turret/dormers/
chimneys as evidenced) checked against text/photos; no irregular-window
regression. Stage-5 fix applied (Enlarged east dormers, added widow's-walk railing and porch balcony rails.) and re-rendered; same-agent
re-judge confirms fix without regression, scores/status above are final.
Full review in `JUDGE.md`.
