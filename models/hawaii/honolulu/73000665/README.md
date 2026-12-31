---
nrhp_ref: 73000665
name: "Walker, H. Alexander, Residence"
state: hawaii
county: Honolulu
city: "Honolulu"
address: "2616 Pali Hwy."
gers_id: 1a62718f-631a-4b96-a519-974367b08796
status: held
held_reason: "assumptive nearest house 26.8m; identity/orientation unverified"
footprint_problem: unsure-match
lon: -157.845405225
lat: 21.3342402125
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000665.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000665.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000665
materials_status: digitized Text+Photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3, materials_color: 3, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "assumptive nearest house 26.8m; identity/orientation unverified"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "photo-reviewed: nomination Text Sec.7 + Photos incl. exterior pp.5-14 cache; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.845405225
  lat: 21.3342402125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a053909f0dbb63c0a3a2fb839255354049a35de00dbb63c0ef7b8ad294553540904f23880ebb63c0cef9ced490553540f043ef9e0dbb63c0909e228788553540cdb5c3ba0cbb63c08268f7f58d553540db85e63a0dbb63c0a3a2fb83925535400e46915a0dbb63c0eb820bc391553540f631d5820dbb63c0914b773293553540a053909f0dbb63c0a3a2fb8392553540
  bbox: [-157.8455239, 21.3341145, -157.8453039, 21.3343021]
publishable: false
---

# 73000665 - Walker, H. Alexander, Residence

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD, independent re-judge HELD mean 3.10 after stage 5 (prior judge mean 3.00; JUDGE.md).

## Evidence

1905 two-story wood-frame Classical Revival: clapboard ground floor, wood-shingle second floor, hip roof with soffited eaves/scroll brackets, hip-roofed porte-cochere on square fluted columns, covered entry porch, two-story partial-octagon projection with shuttered double-hung windows, large two-floor covered lanai with turned balustrade. Photos viewed (interiors, gardens, formal gardens/front+main entry, rear view, Japanese garden).

## Match decision

Nearest candidate 1a62718f (238 m2 house, 26.8 m, score 13.2) chosen assumptively: nearest by 13 m margin, largest detailed OSM house outline at 2616 Pali Hwy set back in 6-acre grounds; other candidates are smaller neighbouring houses 40-63 m away. Flagged assumptive (just over 25 m, no name/address tag).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/tower/marquee features.
3. Materials/refinement: trim bands, pilasters/columns/steps, palette.

## Palette / heights

Pale clapboard/shingle, grey hip roof, dark shutters. Eave 6.8 m, total 9.8 m.

## Gaps

Orientation of lanai/porte-cochere within footprint inferred from photo/text, not surveyed; colours from B/W photos assumed pale. Footprint problem: assumptive nearest house 26.8m; no name/address confirmation.

## Stage 5 fix round (independent re-judge HELD mean 3.10)

Prior independent judge: mean 3.00, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Lower less-dominant hip (total 9.1) with wide eaves and scroll brackets all sides; clapboard shadow lines ground floor vs shingle courses second floor; shuttered octagon windows; french doors to lanai; thickened square fluted columns, denser turned balustrade; covered entry porch separated from porte-cochere.

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
