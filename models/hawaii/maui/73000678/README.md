---
nrhp_ref: 73000678
name: Old Bailey House
state: hawaii
county: Maui
city: Wailuku
address: Iao Valley Rd.
gers_id: fb43d455-c225-40ea-8ccb-f4409c0ff24b
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity unproven: reassignment to 22.1x10.0m rectangle not
  proven to be joined complex; annex outside footprint'
lon: -156.5077765
lat: 20.88749425
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000678
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity unproven: reassignment to 22.1x10.0m rectangle
    not proven to be joined complex; annex outside footprint'
  sculptor_agent: 739971ce-923f-49bb-b736-c5f39e3deea4
  judge_agent: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
  fix_agent: 2f9b3629-368e-4f51-b300-581e83dbc870
  rejudge_agent: 8809c482-49cc-459d-8920-5d81735bc59b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.5077765
  lat: 20.88749425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c11bd2a8409063c06f6589ce32e334409e45ef54409063c0f513ce6e2de33440982f2fc03e9063c0105d50df32e33440bc0512143f9063c0e9b6442e38e33440c11bd2a8409063c06f6589ce32e33440
  bbox:
  - -156.507893
  - 20.887412
  - -156.50766
  - 20.887576
publishable: false
---

# 73000678 - Old Bailey House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly, with a
`FOOTPRINTS` literal carrying GERS ID, Overture version 4 and
lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the
nomination photos. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here.

Evidence label: Text Section 7 (physical appearance) read (OCR scan); Photos PDF 5 photos viewed (original house/annex, Bailey House, lower two floors 1833, painting, cook house and oven).

## Evidence (nomination Section 7, read; photos, viewed)

- "combination of four structures built between 1835 and 1850"; original 1833 Green portion "two story lava stone structure measuring approximately 30'x20' ... 20\" thick walls ... high pitched gable roof covered with wood shingles"
- "lower level opens onto a stone porch (on the south side) covered by a second level wood deck supported by square wood posts which continue to the roof eave"; "small wood porch projects from the wood gable wall of the third level bedroom"
- cookhouse single-story lava stone, wood-shingle gable, "large fireplace and oven ... mass of the oven structure projects beyond the north wall"; 1837 Ogden section shares cookhouse south wall, gable slightly higher; 1842 Bailey joining section, 1850 third levels
- Photo 2: long white-plastered steep-gabled house; Photo 3: two-level south deck/balcony; Photo 5: cookhouse gable, stone chimney/oven, white door

## Match decision

Nearest `a9440214` (9.7 m, 67.0 m2, 9.1 x 7.4 m) REJECTED: that is only the size of the original 30 x 20 ft Green portion, not the joined four-structure complex shown in Photos 1-2. Reassigned to `fb43d455` (20.5 m, 219.4 m2, 22.1 x 10.0 m, long axis 25 deg) west-southwest of the NRHP point, whose length and south long side fit the stepped complex + south deck. `2d00d538` (12.0 x 5.7 m east) and `ecf50493` (southwest) left as possible annex/dining-hall footprints, not modelled. Anchor unverified.

## Stages

1. Massing: footprint-locked volumes and roof forms per Section 7/photos (see sculpt.py comments).
2. Openings/features: documented bay/window/door counts and identity features.
3. Materials/refinement: palette, bands/trim and signature details; candidate judged next by a separate agent.
5. Stage 5 fix (judge HELD 2.50): upper front windows removed from the single-storey west cookhouse (no longer poking into its roof) and regularized across centre/east; cookhouse chimney moved to the west gable end on the ridge line, oven mass and gable porch pulled inside the footprint; deck lattice railing (rails + balusters) and slimmer posts, lighter accent, wall panelization. Reassignment identity/footprint flag and unmodelled dining-hall annex unchanged.

## Palette / heights

Eave 6.2 m / ridge 9.0 m from Photos 2-3 proportion (two levels + gable room); no Overture height. Wall/roof/accent colours in sculpt.py from photos and Section 7 materials.

## Gaps

- Reassignment rests on size/complex convergence; judge should verify identity
- Dining-hall annex (west, Hawaiian hip) not in chosen footprint; interior floor-level changes not modelled; shutter detail simplified

## Judge reviews

# Judge review - 73000678 Old Bailey House

Independent judge (did not sculpt this model). Judge id: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
Date: 2026-12-30. Evidence: README.md, sculpt.py, render.png, nomination Section 7 and photos in .cache-nrhp-text/73000678.pdf / .cache-nrhp-photos/73000678.pdf (pages rendered to PNG and viewed; placeholder/invalid Photos PDFs noted in README where applicable). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Scores are massing/roof, openings/bays, features, materials/color, footprint fit, each /5 in 0.5 steps.

Final scores: 2.5/2.0/2.5/3.0/2.5 = 2.50
Verdict: HELD
Largest discrepancy: Reassignment to a simple 22.1 x 10.0 m rectangular bar is not proven by the photos, and the model forces the four-structure complex into three stepped gable blocks with upper windows poking into the west roof.

## Justification
- Massing/roof 2.5: stepped steep gables, two levels plus gable room, south deck and west cookhouse chimney/oven are attempted. But Section 7 describes four structures (1833 Green 30x20 ft, cookhouse slightly uphill, 1837 Ogden sharing cookhouse south wall, 1842 joining section, 1850 third levels) plus a separate west dining-hall annex with Hawaiian hip roof (Photo 1, left). The model is one linear bar of three same-depth blocks; no detached annex, no uphill/level changes, cookhouse not read as single-storey.
- Openings/bays 2.0: eight uniform upper front windows run across all sections including the 4.2 m-eave west block, where 3.7-5.3 m windows intersect the roof/gable and render as dormer-like holes; only four lower front windows plus two doors, sparse and irregular against Photos 3/5. Openings render triangular/bow-tie, not small shuttered/splayed rectangles. East gable window/porch and west cookhouse door are present in code but barely read.
- Features 2.5: south second-level deck on posts, stone porch below, railing bar, chimney, oven mass and small gable porch are present. Deck posts are heavy black columns, railing is a single bar instead of the lattice railing in Photo 5, deck covers only centre/east, and the oven mass box protrudes west beyond the footprint (u to -11.3) while the chimney sits on the roof slope rather than as the cookhouse gable-end stack in Photo 5 (cookhouse photo).
- Materials/color 3.0: off-white plastered stone and dark wood-shingle roofs are plausible from the black-and-white photos; flat beige with a stone texture label does not convey lava-stone/plaster variation, and accent posts are too black/heavy.
- Footprint fit 2.5 / match plausibility: reassignment argument is weak. Rejecting nearest a9440214 (9.1 x 7.4 m) because it matches only the Green portion does not prove fb43d455 (22.1 x 10.0 m rectangle, 20.5 m away) is the joined complex; a plain rectangle filling exercise is not identity evidence, the dining-hall annex is outside it, and anchor is unverified. Model fills the rectangle (u -11..11, v -5 deck..5) precisely because it was drawn to it. Independent verification against address/site plan/aerial is required before this can pass.
- Regression/detail: candidate.gltf hash-matches rounds/stage-3.gltf. Stage-3 chimney/oven/porch additions added silhouette errors (protruding oven box, roof-slope chimney) without fixing stage-2 window/roof intersections. Fix first: verify identity/footprint, then rebuild section-by-section with correct storey heights and window placement.

Ship with quality noted per SKILL.md; HELD here means below the pass bar and queued for another fix round, not withheld.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.0/3.5/3.5/3.0/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Footprint identity is still unproven — reassignment to the 22.1 x 10.0 m rectangle fb43d455 (20.5 m away, anchor unverified, dining-hall annex outside it) is not verified against address/site plan/aerial, so footprint fit remains 2.5 and the model cannot pass regardless of sculpt fixes.
Regression check: candidate.gltf hash-matches rounds/stage-5.gltf (cce2e21f...), differs from stage-3; upper windows no longer poke into the single-storey west cookhouse roof, chimney is at the west gable end, oven/porch pulled inside footprint, deck has lattice railing and slimmer posts — clear improvement, no new regression; still one linear three-block bar with no detached annex or level changes. Below pass bar (mean 3.10, footprint 2.5); ship with quality noted.
