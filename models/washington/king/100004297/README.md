---
nrhp_ref: '100004297'
nrhp_refs_all:
- '100004297'
name: Beacon Hill School
state: washington
county: King
county_slug: king
city: Seattle
address: 2524 16th Ave. S
gers_id: a4bcee1f-de9f-4041-a568-4ebf0a8b52c9
status: finished
publishable: true
held_reason: null
lon: -122.31133819714287
lat: 47.580287965714284
eave_height_m: 10.4
total_height_m: 13.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004297
  review: pipeline/manual-review/100004297-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/100004297.py
model_file: models/washington/king/models-by-gers/a4bcee1f-de9f-4041-a568-4ebf0a8b52c9.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.31133819714287
  lat: 47.580287965714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 01030000000100000023000000940ca59be9935ec0eb13e5773fca4740118aada0e9935ec0d149a58e44ca474034e72a27eb935ec07e4b4a8b44ca4740f325af29eb935ec03bc6151747ca47404270a653e8935ec04d03f51c47ca47406bef5355e8935ec0b7c71c1549ca47402ee23b31eb935ec03a4a141049ca4740b7802b34eb935ec0fdaf29464cca4740596721a6e9935ec050ae84494cca4740a04495abe9935ec07d06d49b51ca47406fa01bf5eb935ec09548a29751ca47403a0087f5eb935ec08f9fd7e951ca4740aa6d799bed935ec03ba17ce651ca474015f02197ee935ec01222cfe451ca474080304b96ee935ec09b1f7f6951ca4740312e0bdcf0935ec0b3614d6551ca4740b4b002d7f0935ec00fed084c4cca474085a5cbacef935ec0386cb64d4cca4740fc06dca9ef935ec0e0d0008349ca474056ab6521f0935ec04c112a8249ca4740976ce11ef0935ec05f12c2fe46ca4740622b0da1ef935ec0f3d198ff46ca4740a3ec889eef935ec060d67a7544ca47408b3155d5f0935ec0a197f67244ca47404354e1cff0935ec0f28e9d013fca47403953d790ee935ec0458df8043fca4740a4930090ee935ec057128f7a3eca47408c54cecded935ec0ecd1657b3eca4740f794f7cced935ec0166bb8c83dca4740a50f0297ec935ec040ea65ca3dca47403acfd897ec935ec0d48f977f3eca4740ab459feaeb935ec0fe0e45813eca474075a50aebeb935ec07b1684f23eca4740caac399be9935ec063d4b5f63eca4740940ca59be9935ec0eb13e5773fca4740
  bbox:
  - -122.3115759
  - 47.5800105
  - -122.3110551
  - 47.5806248
  index_anchor_offset_m: 0.0
---

# 100004297 — Beacon Hill School

2524 16th Ave. S, Seattle, King County, Washington.

Status **finished**. GERS `a4bcee1f-de9f-4041-a568-4ebf0a8b52c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004297.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- East service facade simplified
- Roof junctions approximated by three hip prisms

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
