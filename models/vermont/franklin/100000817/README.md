---
nrhp_ref: '100000817'
name: United States Post Office and Custom House
state: vermont
county: Franklin
city: St. Albans
address: 40 S. Main St.
gers_id: 1560bd9f-f435-4210-90e7-1dfc0937ea43
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix lands: no windows
  float above roofline, Flemish-bond brick, three-arch loggia with balcony, marble trim. Remaining: 1967
  FOB is still a huge hipped slab, not a three-story flat-roof block, and dwarfs the transverse-gabled
  L core; rondelles/twin chimneys weak. Photos placeholder. No regression.'
lon: -73.08438915
lat: 44.80946451666667
eave_height_m: 8.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000817.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000817.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000817
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix lands: no
    windows float above roofline, Flemish-bond brick, three-arch loggia with balcony, marble trim. Remaining:
    1967 FOB is still a huge hipped slab, not a three-story flat-roof block, and dwarfs the transverse-gabled
    L core; rondelles/twin chimneys weak. Photos placeholder. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: 'merged complex: original L core, workroom and 1967 FOB merged; modelled as gabled
  core + flat addition mass'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.08438915
  lat: 44.80946451666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cb113290674552c00a91c2ab9b674640cea5b8aa6c4552c068db7a979c674640fe9c82fc6c4552c0c460fe0a996746404c378941604552c0a1061dbe96674640768bc0585f4552c09cf639e3a06746405afdc7f8664552c0cb468c43a2674640cb113290674552c00a91c2ab9b674640
  bbox:
  - -73.084777
  - 44.8092878
  - -73.0839445
  - 44.8096394
publishable: false
---

# 100000817 — United States Post Office and Custom House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 1.90); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1938 Colonial Revival post office/custom house: two-story L core under transverse gables, one-story flat workroom wing, Flemish-bond brick and Vermont marble trim (Section 7).
- Symmetrical nine-bay east front, three-arch loggia, iron balcony/French doors, marble cornice/frieze, rondelle gable windows, twin chimneys.
- 1967 three-story flat-roof FOB addition west/south with 1/1 aluminium windows; Photos PDF placeholder, photos in Text PDF.

## Match decision

confident: point-in large footprint. Chosen 1560bd9f-f435-4210-90e7-1dfc0937ea43 score 90.0, dist 0.0m,
area 1588.3m2, Overture height 6.96157169342041, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.08438915, 44.80946451666667), never the NRHP point [-73.08401805699998, 44.809344656000064].
Footprint problem: merged complex: original L core, workroom and 1967 FOB merged; modelled as gabled core + flat addition mass.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.2m/ridge 11.8m; Overture height 7.0m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Rows of windows float detached above the roofline on multiple faces; transverse-gabled L core, three-arch loggia, iron balcony and marble trim are unreadable, the 1967 three-story flat-roof FOB is a huge hipped slab, and Flemish-bond brick renders beige.

Fix applied: 1967 FOB raised to three stories so no windows float, whole-complex band removed, three-arch loggia with balcony, marble trim, rondelles. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
