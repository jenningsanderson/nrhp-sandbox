---
nrhp_ref: '83001065'
nrhp_refs_all:
- '83001065'
name: Kennedy Building
state: montana
county: Gallatin
county_slug: gallatin
city: West Yellowstone
address: 127 Yellowstone Ave.
gers_id: 1358fb16-8fef-43ee-a4df-262348017ef5
status: finished
publishable: true
held_reason: null
lon: -111.1010934875
lat: 44.658974525
eave_height_m: 5.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001065
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'PROVISIONAL match: L footprint (south block 14.5x13.2m + NE rear block) likely
    merges adjacent commercial fabric/rear additions the text says function as one building; modelled
    as main hall + light rear wing within footprint, adjacent lower storefronts in photo p.1 not modelled.
    Identity/footprint needs coordinator review.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001065.py
model_file: models/montana/gallatin/models-by-gers/1358fb16-8fef-43ee-a4df-262348017ef5.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.1010934875
  lat: 44.658974525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000008000000807edfbf79c65bc0ce6850d955544640bd5de5bf76c65bc0816fe4cb55544640052450b376c65bc060cec7105b544640d5cdc5df76c65bc0dccfce0e5d5446404b40a77b78c65bc0a141542b5d544640ec376e8c78c65bc0733ff1ad595446408c88bdab79c65bc03db665c059544640807edfbf79c65bc0ce6850d955544640
  bbox:
  - -111.101181
  - 44.6588683
  - -111.1009949
  - 44.6590933
  index_anchor_offset_m: 5.13
---

# 83001065 — Kennedy Building

127 Yellowstone Ave., West Yellowstone, Gallatin County, Montana.

Status **finished**. GERS `1358fb16-8fef-43ee-a4df-262348017ef5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Log building with structural log columns two feet in diameter which support an extended gable roofed projection over the entry and sidewalk
- Sawn/ half-log vertical siding used decoratively on front facade
- heavy, almost exaggerated, rustic facade ornamentation
- Interior access to adjacent buildings to the east and west
- South elevation - Menzel's Curios
- N/Rear elevation Menzel's Curios

## Footprint mismatch

PROVISIONAL match: L footprint (south block 14.5x13.2m + NE rear block) likely merges adjacent commercial fabric/rear additions the text says function as one building; modelled as main hall + light rear wing within footprint, adjacent lower storefronts in photo p.1 not modelled. Identity/footprint needs coordinator review.

## Gaps

- Provisional NRHP-Overture match; footprint may include adjacent buildings (text: three function as one)
- Sign lettering (PARK SOUVENIRS/CURIOS) not modelled; sign band only
- Storefront bay rhythm obscured by car in photo p.1; mullion spacing inferred
- Side/rear fenestration partly inferred; rear wing form from photo p.3 only
- Eave 4.0m/peak 8.4m by photo proportion; manifest area-default total was 8.05m
- Central front strip interpreted as log/chimney element; exact function not stated in text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
