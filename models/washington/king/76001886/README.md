---
nrhp_ref: '76001886'
nrhp_refs_all:
- '76001886'
name: Ballinger House
state: washington
county: King
county_slug: king
city: Seattle
address: 1733 39th Ave.
gers_id: ee65378b-c8a5-4e2b-baea-857998752297
status: finished
publishable: true
held_reason: null
lon: -122.28360039230769
lat: 47.61744999230769
eave_height_m: 6.4
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001886.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001886.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001886
  review: pipeline/manual-review/76001886-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: Footprint oversize (~264m2 vs ~175m2 house+veranda) but E-facade orientation/veranda
    outline correct; fit 2.8/5.
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review
    not claimed) judgeSelfCheck: features=4.0, footprint=2.8, massing=3.5, materials=3.5, openings=3.0
    reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/76001886.py
model_file: models/washington/king/models-by-gers/ee65378b-c8a5-4e2b-baea-857998752297.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.28360039230769
  lat: 47.61744999230769
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000b8d2c66c24925ec0afe87bb207cf47405ecf7c7324925ec089a4ccbc0bcf4740c22ff5f326925ec0e2a716b60bcf47406310b3f226925ec0187959130bcf47401b5eb5d727925ec05a3ad5100bcf4740694018d327925ec031f5a91908cf47405d644c0b28925ec09d35d31808cf474033e59e0928925ec008347d1b07cf4740869eded627925ec09df3531c07cf4740277f9cd527925ec02695df5806cf47404c4ae6fd24925ec0f710436106cf474076c993ff24925ec08569ceb007cf4740b8d2c66c24925ec0afe87bb207cf4740
  bbox:
  - -122.2836941
  - 47.6173812
  - -122.2834732
  - 47.6175457
  index_anchor_offset_m: 0.84
---

# 76001886 — Ballinger House

1733 39th Ave., Seattle, King County, Washington.

Status **finished**. GERS `ee65378b-c8a5-4e2b-baea-857998752297`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001886.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint oversize (~264m2 vs ~175m2 house+veranda) but E-facade orientation/veranda outline correct; fit 2.8/5.

## Gaps

- Footprint 264m2 vs house+veranda ~175m2 oversize
- Polygonal bay approximated as box at veranda plane
- Gablets omitted as separate caps

## Judge / review summary

Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review not claimed) judgeSelfCheck: features=4.0, footprint=2.8, massing=3.5, materials=3.5, openings=3.0 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
