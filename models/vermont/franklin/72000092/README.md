---
nrhp_ref: '72000092'
name: Houghton House
state: vermont
county: Franklin
city: St. Albans
address: 86 S. Main St.
gers_id: 4dcabd88-8396-4328-9890-68009a727f0c
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; White walls and
  seated chimneys fix the stage-3 tan/floating-chimney defects and a columned porch is added; still held
  because the porch slab runs across the main front instead of reading as the north/ell porch (regression),
  the five-bay shuttered front and fanlight/Palladian window remain sparse/distorted, and belt courses
  are weak.
lon: -73.08451936
lat: 44.807600380000004
eave_height_m: 6.8
total_height_m: 10.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000092
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; White walls and
    seated chimneys fix the stage-3 tan/floating-chimney defects and a columned porch is added; still
    held because the porch slab runs across the main front instead of reading as the north/ell porch (regression),
    the five-bay shuttered front and fanlight/Palladian window remain sparse/distorted, and belt courses
    are weak.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.5
footprint_problem: merged main/ell/porch footprint; porch zone simplified
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.08451936
  lat: 44.807600380000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000013f241cf664552c0773870bd5c674640018aecde654552c01b1d46f762674640f5ec03da674552c0a98f7692636746405a565007684552c05d26796462674640b89ad07f6a4552c0aa05402663674640cfc2f92f6b4552c0ca8cb7955e6746407dcad69f694552c07d09151c5e6746400be1e2f2694552c0ef9c1cf45b6746400095850a694552c019c0a5ad5b674640065559ca684552c006aba0585d67464013f241cf664552c0773870bd5c674640
  bbox:
  - -73.0846672
  - 44.8074853
  - -73.0843427
  - 44.8077262
publishable: false
---

# 72000092 — Houghton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1800 Federal house, basement + 2 stories, five-bay east front, rectangular main block with west ell, stone foundation (old-form Section 7).
- Flush wide-board front, clapboard elsewhere, hip main roof/gable ell, three brick chimneys, fanlight entrance and Palladian window above.
- c.1915 north porch on fluted Greek columns, three belt courses; photo shows white five-bay house with shutters.

## Match decision

defensible weak match: nearest footprint 14.9m, main + ell plan. Chosen 4dcabd88-8396-4328-9890-68009a727f0c score 25.1, dist 14.9m,
area 437.7m2, Overture height 8.8, name None,
evidence ['dist 14.9m']. Anchor = footprint ring vertex-mean
(-73.08451936, 44.807600380000004), never the NRHP point [-73.08420963299994, 44.80750986900006].
Footprint problem: merged main/ell/porch footprint; porch zone simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.6m; Overture height 8.8m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.3 (massing/roof 3.0,
openings/bays 2.0, features 2.0, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Hip main block + ell read, but one chimney floats detached above roof, five-bay shuttered front/fanlight/Palladian window are distorted black X openings, belt courses read as rails, north Greek-column porch absent, walls tan vs white flush-board/clapboard. Identity: defensible weak match: nearest footprint 14.9m, main + ell plan. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Five-bay front now reads with shuttered sash both floors, fanlight over the entry and a Palladian window (arched centre, narrow flanks) above; belt courses are flush trim strips instead of projecting rails; the north porch is built out with deck, entablature, shed roof, six Greek columns and balustrade; all three chimneys are seated on their ridges (the ell chimney previously floated detached) in dark masonry; walls render white flush-board/clapboard.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
