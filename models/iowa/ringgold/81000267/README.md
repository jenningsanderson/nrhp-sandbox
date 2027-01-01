---
nrhp_ref: '81000267'
name: Ringgold County Courthouse
state: iowa
county: Ringgold
city: Mount Ayr
address: Madison St.
gers_id: 1581c828-1574-4971-af5a-be126d8d969d
status: held
held_reason: "independent stage-5 re-judge mean 3.00 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
footprint_problem: too-small
lon: -94.24102515
lat: 40.71269590
eave_height_m: 11.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000267
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 1.5}
  footprint_problem: too-small
  held_reason: "independent stage-5 re-judge mean 3.00 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W2-1; see JUDGE.md"
  publishable: false
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.24102515
  lat: 40.71269590
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000572767286e8f57c0847b0a25385b44408181d6b26b8f57c048ed8f41385b4440643a19c16b8f57c0c40204183b5b444039e0a9366e8f57c000917efb3a5b4440572767286e8f57c0847b0a25385b4440
  bbox: [-94.2411019, 40.7126509, -94.2409484, 40.7127409]
publishable: false
---

# 81000267 - Ringgold County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/text. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held after independent stage-5 re-judge**.
Nomination Text+Photos PDFs fetched cache-first sequentially paced from NPS
pdfhost (no 429) and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed unless labelled)

- 1926-27 present courthouse, approx 86x91 ft, brick and concrete, three stories (with attic/jail in later accounts), budget-classical/Beaux-Arts stripped to minimal forms, prominently sited on courthouse square, Madison between Fillmore and Taylor; upper window portions filled, aluminium windows/doors at nomination. Photos viewed: east/north elevations, flat roof, stone trim bands and projecting cornice, regular tall window bays, no tower/spire on present building (102 ft tower was demolished 1883-84 predecessor).

## Match decision

Top candidate 1581c828 kept but only as a fragment: 122 m2, 13.0x9.9 m vs nomination 86x91 ft (727 m2); no footprint near the square approaches courthouse size in the extract, surrounding footprints are square-fronting commercial/residential buildings. Model built to nomination dimensions centred near NRHP point, extending well beyond fragment outline. Anchor unverified. **footprint_problem: too-small**.

## Stages

1. Massing: footprint-rooted volumes and roof form from nomination/photos.
2. Openings/features: regular rectangular window/door openings in evidenced bays (no fan-triangulated window polys), entrances and identity features.
3. Materials/refinement: wall material with baseColorFactor, trim/bands/cornice/foundation, candidate = stage 5, held pending independent re-judge.

## Palette / heights

Eave 11.6 m, total 12.4 m. Wall [0.52, 0.28, 0.2, 1], roof [0.32, 0.31, 0.3, 1].

## Gaps

- pending-judge; Overture footprint is a 122 m2 fragment of an approx 727 m2 courthouse (too-small), full massing from nomination dimensions; anchor unverified
- Silhouette checked against nomination/photos: no invented statue/spire; any tower/sign/chimney modelled only where evidenced above.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads (not centroid fan-triangles), sculptor centre set to plan centre so outward offsets point out, openings/bands proud of 1.2 m wall panels, dark accent glazing with trim only as frame border; materials keep explicit baseColorFactor. Regression: bay rhythm/heights otherwise unchanged, no invented statue/spire/signage. Footprint rechecked in extract hidden_files/iowa-2026-12-31/overture-iowa-w123.json: 178 footprints within 300 m of the anchor, none approaches the documented 86x91 ft (~727 m2) courthouse; nearest is the current 1581c828 fragment itself (121 m2, 13.0x9.9 m, Microsoft ML), next nearest 25 m away at 57 m2, largest within 155 m only 425 m2. No reassignable full footprint, so documented-dims model retained with footprint_problem too-small flagged honestly, anchor unverified. Regularised 7/7/6/6 tall bays, strengthened stone frieze/cornice/bands, entrance pilasters+entablature+steps, segmented flat roof behind parapet walls (no pyramidal read), no tower (demolished predecessor). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged (stage-3 judge, see JUDGE.md).

## Re-Judge — stage 5 (independent, 2026-12-31)

HELD, mean 3.00 (massing/roof 3.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 1.5); footprint_problem: too-small; publishable: false. Largest discrepancy: Footprint rooting: model extends far beyond fragment outline (fp gate fails regardless of facade quality). Secondarily three equal floors vs photo basement + two main floors + wide stone frieze/attic band, and paired-window grouping only partly read. Full review in JUDGE.md (Re-Judge section). Index/county README sync is coordinator's.
