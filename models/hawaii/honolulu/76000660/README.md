---
nrhp_ref: 76000660
name: "Aloha Tower"
state: hawaii
county: Honolulu
city: "Honolulu"
address: "Pier 9, Honolulu Harbor"
gers_id: ba3a9a47-26fa-4552-b1ff-f272b0062491
status: held
held_reason: "merged/split terminal footprint; tower position inferred"
footprint_problem: too-big
lon: -157.86334095
lat: 21.30572435
eave_height_m: 42.0
total_height_m: 56.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000660
materials_status: digitized Text+Photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "merged/split terminal footprint; tower position inferred"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "photo-reviewed: nomination Text Sec.7 + Photos cache; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.86334095
  lat: 21.30572435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003670ac30a2bb63c010559d7a494e3540783760a1a0bb63c032f9b028364e3540d5f2b9c99ebb63c075594c6c3e4e3540932b0659a0bb63c053b538be514e35403670ac30a2bb63c010559d7a494e3540
  bbox: [-157.8635486, 21.3055139, -157.8631333, 21.3059348]
publishable: false
---

# 76000660 - Aloha Tower

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD, independent re-judge HELD mean 3.20 after stage 5 (prior judge mean 2.70; JUDGE.md).

## Evidence

184-foot (56.1 m) ten-story concrete tower, modernistic Gothic: accentuated vertical lines, corner square pylons with vertical slot arched windows, convex pointed hip roofs, higher central roof with widow's walk, dormers, mast with cross-arm, clock faces with ALOHA lettering, white painted exterior, 10th-floor observatory balcony. Photos viewed (tower top/clocks, full tower from Pier 10).

## Match decision

Nearest f794ddf8 'Harbor Square' (6651 m2 apartments) REJECTED wrong-name/oversize. Chosen ba3a9a47 (1037 m2, height 33 m in Overture, 36.9 m) east half of shared-edge pair with 0dc34015: convergence Pier 9 harbourfront position + tall height tag vs surrounding low terminal/marketplace masses. Flagged merged/split terminal footprint; tower modelled on east portion, low base across footprint.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/tower/marquee features.
3. Materials/refinement: trim bands, pilasters/columns/steps, palette.

## Palette / heights

White concrete, green-grey pointed hip roofs, dark clocks/slots. Eave 42.0 m, total 56.1 m.

## Gaps

Low terminal/marketplace base simplified; clock hands/ALOHA lettering abstracted as dark discs/band; mast simplified. Footprint problem: merged/split terminal footprint; tower position within footprint inferred.

## Stage 5 fix round (independent re-judge HELD mean 3.20)

Prior independent judge: mean 2.70, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Convex-profile pointed hips (stacked tiers) in dark stucco tone, central roof higher than corner pylons; ten floors of 3-window bands per face; large pale clock discs; projecting observatory balcony with ALOHA parapet + railing; dormers, widow's-walk rail, taller mast with cross-arm; invented west terminal trapezoid removed.

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
