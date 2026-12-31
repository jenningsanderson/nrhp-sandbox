---
nrhp_ref: 73000666
name: "Washington Place"
state: hawaii
county: Honolulu
city: "Honolulu"
address: "320 Beretania St."
gers_id: 352f7022-cc6e-4bd6-8360-c088934b9706
status: held
held_reason: "mean 3.40 below 3.5 bar; roof/ells still blank-slab like"
footprint_problem: none
lon: -157.85669575
lat: 21.308776075
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000666.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000666.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000666
materials_status: digitized Text+Photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 3, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: "mean 3.40 below 3.5 bar; roof/ells still blank-slab like"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "photo-reviewed: nomination Text Sec.7 + Photos cache; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.85669575
  lat: 21.308776075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000003b06bf686abb63c060483dfa154f35409c16bce86bbb63c093e4b9be0f4f35408478c9a46bbb63c02f2bb92f0c4f3540373a42616bbb63c0c66cc9aa084f3540b45b261e6bbb63c0862d8727054f354043bae9e06abb63c01b2fdd24064f3540b8e287ef69bb63c0c2fa3f87f94e35401edc42fc68bb63c0e981ea7afd4e35401af9bce269bb63c0197f9186094f354003194ba268bb63c02e6700b90e4f3540920145d168bb63c039ad252e114f35403b2300ee68bb63c0aa6807b7104f3540d307dc0469bb63c04ad05fe8114f35403ed23b7069bb63c0272ec72b104f3540c4be53b769bb63c073d30be3134f3540704a2f206abb63c04a2c8430124f35403b06bf686abb63c060483dfa154f3540
  bbox: [-157.8569225, 21.308495, -157.8565227, 21.3089291]
publishable: false
---

# 73000666 - Washington Place

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 3,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD, independent re-judge HELD mean 3.40 after stage 5 (prior judge mean 3.10; JUDGE.md).

## Evidence

1844-47 two-and-half-story coral-stone/wood Greek Revival: almost-square 2-story core, peristyle two-tier verandah (square coral columns below, Tuscan above), symmetrical French doors, central entrance fanlight/sidelights, hipped shingle roof, porte-cochere 1921-22, eastern Glassed Lanai ell + Open Lanai + pavilion, rear ells. NHL nomination text read; photos viewed (front path, two-tier verandah elevations).

## Match decision

Top candidate 352f7022 named 'Washington Place' score 56.8, polygon-overlap 1.00, 921.7 m2. Second d6aa4a90 'Hawaii Governor's Mansion' REJECTED: that is the 2002 non-contributing governor's house east, described in nomination. Margin by exact name + overlap.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/tower/marquee features.
3. Materials/refinement: trim bands, pilasters/columns/steps, palette.

## Palette / heights

White painted coral stone/ship-lap, grey shingle hip roof. Eave 7.6 m, total 11.2 m.

## Gaps

Rambling eastern/rear ells simplified to lanai masses; verandah columns regularised; interior not modelled. Footprint problem: none.

## Stage 5 fix round (independent re-judge HELD mean 3.40)

Prior independent judge: mean 3.10, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Nearer-square core wrapped by deep two-tier peristyle verandah on south+east+west (square coral columns below, Tuscan above, rails, granite steps); Glassed Lanai as multi-pane window-wall; pavilion six-over-six windows; fanlight + sidelights; steeper hip (total 11.6); coral coursing lower / ship-lap lines upper.

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
