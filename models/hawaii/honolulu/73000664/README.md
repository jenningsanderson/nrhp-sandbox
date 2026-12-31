---
nrhp_ref: 73000664
name: "U.S. Immigration Office"
state: hawaii
county: Honolulu
city: "Honolulu"
address: "595 Ala Moana Blvd."
gers_id: 308234cb-4f2a-4d63-823f-095621a40776
status: held
held_reason: "one footprint of 4-5 building complex; other contributing buildings not modelled; Dickey roof/portico still weak"
footprint_problem: one-of-several
lon: -157.86380863125
lat: 21.2997702
eave_height_m: 5.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000664.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000664.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000664
materials_status: digitized Text+Photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 2.70
  scores: {massing_roof: 2.5, openings_bays: 3, features: 2.5, materials_color: 3, footprint_fit: 2.5}
  footprint_problem: one-of-several
  held_reason: "one footprint of 4-5 building complex; other contributing buildings not modelled; Dickey roof/portico still weak"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "photo-reviewed: nomination Text Sec.7 + Photos 1-4 cache; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.86380863125
  lat: 21.2997702
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000f66805e1a5bb63c01d14de2fb04c354084f5dac7a5bb63c01b5b199ea84c35400f5b1f7ba2bb63c0deacc1fbaa4c3540005a4e9da2bb63c091048651b54c35401107bfc3a3bb63c00f6e217eb44c35408571dccea3bb63c06cc60ecfb74c35407714e7a8a3bb63c007b9e6e9b74c354003efe4d3a3bb63c000416fe0c44c3540ac10a0f0a3bb63c00c4b4dccc44c3540dcab45faa3bb63c0ffd8dab1c74c3540862f5dd2a2bb63c0abeeec86c84c3540772e8cf4a2bb63c094cf3ccad24c354037f9d280a6bb63c0ef963f3ad04c35409c06fb65a6bb63c03a1f9e25c84c3540bd474783a5bb63c0044e5bc8c84c35409d7f6033a5bb63c029d604acb04c3540f66805e1a5bb63c01d14de2fb04c3540
  bbox: [-157.8640751, 21.2994479, -157.8635841, 21.3000914]
publishable: false
---

# 73000664 - U.S. Immigration Office

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD, independent re-judge HELD mean 2.70 after stage 5 (prior judge mean 2.60; JUDGE.md).

## Evidence

1934 Dickey/Clayton immigration complex: low cream-stucco masses, high double-pitched green/russet tile hip (Dickey) roofs, administration building facing Ala Moana with long shallow court and lofty Chinese-detail entrance portico with aluminum grille; receiving building 2-story with porches/overhanging eaves. Photos 1-4 viewed (NW-SE general, main entrance, grounds/admin+holding, grille detail).

## Match decision

Nearest shed 3931128b and Hawaii Pacific Waterfront Plaza 25e777e5 REJECTED (wrong name/oversize). Chosen 308234cb named exactly 'United States Immigration Office' (2093 m2) 149.7 m south of NRHP point: exact-name convergence overrides point offset; flagged complex (one footprint of 4-5 building complex, other contributing buildings not in this footprint).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/tower/marquee features.
3. Materials/refinement: trim bands, pilasters/columns/steps, palette.

## Palette / heights

Cream stucco, green tile Dickey hips, dark teal grille/doors. Eave 5.8 m, total 10.2 m.

## Gaps

Detention/lounging/garage buildings outside chosen footprint not modelled; portico grille abstracted; roof tile variegation single green tone. Footprint problem: complex: exact-name footprint 149.7m from NRHP point; other contributing buildings outside footprint not modelled.

## Stage 5 fix round (independent re-judge HELD mean 2.70)

Prior independent judge: mean 2.60, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Dickey double-pitched hips (flared lower pitch + steep upper pitch, russet pitch-break tile row, wide eaves) replacing flat slabs; lofty portico with grille panel + pale bars, terra-cotta entablature, double-pitch cap; columned lanai shading strips; regular arched openings on all long elevations; deeper green roof, russet accent. Heights eave 5.2/total 11.4.

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
