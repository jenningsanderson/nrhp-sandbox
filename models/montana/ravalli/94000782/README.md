---
nrhp_ref: '94000782'
nrhp_refs_all:
- '94000782'
name: DeNayer House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 327 Main
gers_id: 68851cde-3558-42b9-b88d-fdd70b4ab81f
status: finished
publishable: true
held_reason: null
lon: -114.09419294666667
lat: 46.50885984
eave_height_m: 6.29
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000782
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Provisional/low-confidence match: Overture polygon ~20x12m rotated; house+porch
    ~11x13m fits east/south/north edges, irregular west tail likely rear addition/outbuilding merged —
    modelled as lower rear addition only, west tail not filled.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000782.py
model_file: models/montana/ravalli/models-by-gers/68851cde-3558-42b9-b88d-fdd70b4ab81f.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09419294666667
  lat: 46.50885984
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000f0000002df98ed005865cc0d6a9f23d23414740bb96355607865cc06bf3ffaa23414740fc6eba6507865cc0be672442234147401ffde54908865cc0ee47e58123414740f0a65b7608865cc0369ebe54224147404f39cbd108865cc03cd1bf6e2241474013ab50ee08865cc0c5724bab21414740b401d88008865cc042c2418c214147404fdda68908865cc066e0db4f21414740e48810b207865cc08afe75132141474091a1bec007865cc0efaf79b0204147408c32761d05865cc01f4ebbf31f41474021510da004865cc012667f4523414740aa5f8ec305865cc077fddd96234147402df98ed005865cc0d6a9f23d23414740
  bbox:
  - -114.0942951
  - 46.5087876
  - -114.0940323
  - 46.508901
  index_anchor_offset_m: 2.19
---

# 94000782 — DeNayer House

327 Main, Stevensville, Ravalli County, Montana.

Status **finished**. GERS `68851cde-3558-42b9-b88d-fdd70b4ab81f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000782.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, frame, transitional Queen Anne/Colonial Revival style residence
- modified cross plan with the main axis running east to west
- medium-pitched, combination hipped and gabled roof, covered with wood shingles
- principal facade faces east toward Main Street
- gabled, windowless, wall dormer, covered with imbricated wood shingles
- bay window is located beneath the roof on the north half of the porch

## Footprint mismatch

Provisional/low-confidence match: Overture polygon ~20x12m rotated; house+porch ~11x13m fits east/south/north edges, irregular west tail likely rear addition/outbuilding merged — modelled as lower rear addition only, west tail not filled.

## Gaps

- Window units largely removed at nomination; 1/1 pattern restored from text
- Rear-west addition form inferred from p.9 only
- Imbricated dormer shingles represented by roof material, not individual shingles

## Judge / review summary

_No judge/review summary recorded in index.yaml._
