---
nrhp_ref: '82002622'
name: Baird, E. J., House
state: iowa
county: Iowa
city: Millersburg
address: Jackson and Fremont Sts.
gers_id: 443cf43e-f1aa-4a08-8b20-5f458e07d906
status: held
held_reason: "Footprint is a 10x27.6 m rectangle merging house with long south garage/wing (photo 1); house modelled at north end with low garage mass south, so footprint fit is poor though house form is evidenced; encircling porch does not read in render and openings are irregular."
footprint_problem: too-big
lon: -92.1588936
lat: 41.57248
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002622
quality:
  verdict: HELD
  mean: 2.8
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 3.0, materials_color: 3.5, footprint_fit: 2.0}
  footprint_problem: too-big
  held_reason: "Footprint is a 10x27.6 m rectangle merging house with long south garage/wing (photo 1); house modelled at north end with low garage mass south, so footprint fit is poor though house form is evidenced; encircling porch does not read in render and openings are irregular."
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.1588936
  lat: 41.57248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000850838842a0a57c0fe2b2b4d4ac944405a0d897b2c0a57c0fe2b2b4d4ac944402b89ec832c0a57c08542041c42c944406dc669882a0a57c08542041c42c94440850838842a0a57c0fe2b2b4d4ac94440
  bbox: [-92.15898132324219, 41.57232666015625, -92.15884399414062, 41.57258605957031]
publishable: false
---

# 82002622 - Baird, E. J., House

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

Nomination: 1888 2.5-story frame, brick foundation/raised basement, clapboard with fish-scale shingles on front pavilion/gable ends/bays, cross-gabled asbestos roof, Victorian Gothic vergeboard, Queen Anne two-story east bay with pyramidal roof, Eastlake sunburst front dormer, eave brackets, encircling porch with lattice base/spindle balustrade/turned posts, stained-glass attic windows, paneled chimneys. Photos viewed: wide front porch, cross-gable pavilion, low south garage wing.

## Match / footprint

GERS `443cf43e-f1aa-4a08-8b20-5f458e07d906` v4 from overture-iowa-w123.json.
footprint_problem: **too-big**. Footprint is a 10x27.6 m rectangle merging house with long south garage/wing (photo 1); house modelled at north end with low garage mass south, so footprint fit is poor though house form is evidenced.

## Stages

1. Massing on footprint/documented size. 2. Openings/features per evidence.
3. Materials/refinement, judged. 5. Fix: Thickened porch posts, added porch rails/brackets, east bay pyramid cap and attic stained-glass pair.

## Palette / heights

Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.35, 0.32, 1], accent [0.16, 0.19, 0.22, 1], texture clapboard.
Eave 7.0 m, total 10.8 m (documented/photo proportion).

## Gaps

Front orientation inferred north; garage date/form from photo only; ornament simplified.

## Judge (same-agent, labelled not independent, 2026-12-31)

Stage-3 verdict HELD, mean 3.2
(massing/roof 3.5, openings/bays 3.5, features 3.5,
materials/color 3.5, footprint fit 2.0); footprint_problem too-big.
Largest discrepancy: House+porch+bay read well but merged garage dominates footprint; porch posts thin. Regression/detail: openings regular,
bay rhythm checked, silhouette details (roof form, tower/turret/dormers/
chimneys as evidenced) checked against text/photos; no irregular-window
regression. Stage-5 fix applied (Thickened porch posts, added porch rails/brackets, east bay pyramid cap and attic stained-glass pair.) and re-rendered; same-agent
re-judge confirms fix without regression, scores/status above are final.
Full review in `JUDGE.md`.

## Independent Re-Judge (stage-5, 2026-12-31)

Independent judge (did not sculpt this model); viewed `render.png` against the nomination evidence summarized above; verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`. Scores: massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.5, footprint fit 2.0; **mean 2.8, HELD** (pass bar mean >=3.5, none <3, fit >=3). footprint_problem: too-big; publishable: false.
Largest discrepancy: cross gables, east-bay pyramid cap, chimneys and white clapboard present, but merged south garage dominates foreground and the evidenced encircling porch with lattice/spindle/turned posts, vergeboard and fish-scale shingles barely read; front pavilion orientation unclear. Regression/detail: house sash broadly placed but several openings/garage windows render as irregular triangles; dormer/chimneys present, no statue/spire error; stage-5 porch thickening still reads as thin slabs.
