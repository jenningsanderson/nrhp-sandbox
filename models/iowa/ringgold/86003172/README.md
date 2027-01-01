---
nrhp_ref: '86003172'
name: Shay, Lee, Farmhouse
state: iowa
county: Ringgold
city: Maloy
address: Off CR P27
gers_id: 007dec77-530e-4326-a2ac-d6b00b496490
status: held
held_reason: "independent stage-5 re-judge mean 3.20 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
footprint_problem: none
lon: -94.38270350
lat: 40.68678650
eave_height_m: 6.9
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003172
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: "independent stage-5 re-judge mean 3.20 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W2-1; see JUDGE.md"
  publishable: false
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.38270350
  lat: 40.68678650
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000004f92ae997c9857c0a089b0e1e9574440427c60c77f9857c0e2783e03ea574440fab5f5d37f9857c0f54bc45be757444008cc43a67c9857c0b35c363ae75744404f92ae997c9857c0a089b0e1e9574440
  bbox: [-94.382802, 40.686744, -94.382605, 40.686829]
publishable: false
---

# 86003172 - Shay, Lee, Farmhouse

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

- 1919-20 Tudor Revival two-storey frame house, white narrow clapboard, red brick foundation, rectangular core 33x25 ft; two-storey solarium wing centred west, two-storey tower centred north rear, shallow two-storey east rear wing, main-floor east bay with balcony above, centred front portico with flanking cantilevered second-floor bays/wall dormers, massive tapered wooden piers grouped in threes, solid scrolled/angled brackets, full-length front pent roof, butt-flared bargeboards/boxed eaves on steep main gables, broad belt courses/water table/frieze, corner boards, four-vertical-light upper sash, sidelights flanking lower front windows and balcony door, two chimney stacks from plan centre (ridge and north rear). Photos viewed.

## Match decision

Top candidate 007dec77 accepted: point-in-footprint, score 90, 147.6 m2, 16.6x9.4 m, consistent with core plus east/west wings; neighbouring 0df7536a/7047e1e2 are outbuildings/garage scale and position. Anchor unverified. **footprint_problem: none**.

## Stages

1. Massing: footprint-rooted volumes and roof form from nomination/photos.
2. Openings/features: regular rectangular window/door openings in evidenced bays (no fan-triangulated window polys), entrances and identity features.
3. Materials/refinement: wall material with baseColorFactor, trim/bands/cornice/foundation, candidate = stage 5, held pending independent re-judge.

## Palette / heights

Eave 6.9 m, total 9.7 m. Wall [0.88, 0.86, 0.8, 1], roof [0.3, 0.29, 0.28, 1].

## Gaps

- pending-judge; footprint matches core+wings but portico/bay/bracket detail is token at this scale; anchor unverified
- Silhouette checked against nomination/photos: no invented statue/spire; any tower/sign/chimney modelled only where evidenced above.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads (not centroid fan-triangles), sculptor centre set to plan centre so outward offsets point out, openings/bands proud of 1.2 m wall panels, dark accent glazing with trim only as frame border; materials keep explicit baseColorFactor. Regression: bay rhythm/heights otherwise unchanged, no invented statue/spire/signage. Centred portico rebuilt gabled (ridge front-to-back, entablature) on thickened triple piers; cantilevered front bays now paired regular windows, lower front windows sidelit; enlarged scrolled brackets, belt course, bargeboard eaves trim; two chimneys retained. Footprint none, anchor unverified. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged (stage-3 judge, see JUDGE.md).

## Re-Judge — stage 5 (independent, 2026-12-31)

HELD, mean 3.20 (massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.5); footprint_problem: none; publishable: false. Largest discrepancy: Front symmetry muddled: photo centred gabled portico flanked by two matching cantilevered gabled wall-dormer bays with pent roofs; render portico piers thin/token, dormer bays/brackets/bargeboards not symmetrically legible, side wing windows oversized, some openings float/overlap triangulated walls. Full review in JUDGE.md (Re-Judge section). Index/county README sync is coordinator's.
