---
nrhp_ref: '00001567'
nrhp_refs_all:
- '00001567'
name: Slayton Mercantile Co.
state: montana
county: Golden Valley
county_slug: golden_valley
city: Lavina
address: 23 Main St.
gers_id: 95f828d2-5249-4367-a090-a53e082d9952
status: finished
publishable: true
held_reason: null
lon: -108.93842003846154
lat: 46.294787638461536
eave_height_m: 6.02
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001567
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001567.py
model_file: models/montana/golden_valley/models-by-gers/95f828d2-5249-4367-a090-a53e082d9952.gltf
index: models/montana/golden_valley/index.yaml
anchor:
  lon: -108.93842003846154
  lat: 46.294787638461536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d000000fee263c10e3c5bc001b4f7f3b72547404285d9ba0a3c5bc0f5a91908b8254740305f03c70a3c5bc088855ad3bc25474093a23ac20e3c5bc0bd0ee6c0bc254740703f85c80e3c5bc00311983dbf2547404b1e4fcb0f3c5bc086938f38bf254740f81ff4c70f3c5bc0e6fd24e3bd254740390f82e90f3c5bc0513e4ee2bd2547401cb1bbe50f3c5bc01788f94dbc254740f1b270a3123c5bc05e4e6441bc254740b5f6e39b123c5bc06c92c437b925474052e1bec40e3c5bc03609394ab9254740fee263c10e3c5bc001b4f7f3b7254740
  bbox:
  - -108.9386376
  - 46.2946763
  - -108.9381549
  - 46.2948987
  index_anchor_offset_m: 3.33
---

# 00001567 — Slayton Mercantile Co.

23 Main St., Lavina, Golden Valley County, Montana.

Status **finished**. GERS `95f828d2-5249-4367-a090-a53e082d9952`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001567.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large brick, two-story building is a good example of turn of the 20th century Western commercial architecture
- building consists of two rectangular masses connected by one door. The larger (front) portion measures 59 ft x 46 ft, while the rear portion measures 58 ft x 30 ft, and is lower in height
- Both sections have flat roofs, the east side containing two interior chimneys, and the west containing four
- primary (east) elevation is constructed of hard yellow brick, while the south, north, and west elevations are red brick
- plate glass windows flank a double entry door that is set back into an alcove. A green awning extends the length of the front facade
- second story has five, evenly-spaced double-hung sash windows. The windows feature gray stone sills

## Gaps

- FOOTPRINT PARTIAL MISMATCH: ML polygon north tab (approx x -6.8..-2.0, y 6.5..14.9 in footprint-local metres) is a low annex/adjacent building (photo p.7), not in the 1910 two-mass description; omitted from model. Main masses built to text dimensions rooted at footprint east/south edges; ML outline is inflated vs 59x46/58x30 ft.
- ML height 6.02 m rejected as incompatible with two commercial stories + parapet; front parapet 8.35 m, rear 7.35 m inferred from photos/door scale.
- Only four material slots in writer: east wall = yellow brick texture, red-brick elevations = solid roof-material color, flat roofs/awning/sign bands = dark accent (awning green-black); sign lettering is simplified block geometry, not a texture.
- South west-bay upper count 4 from photo p.5 (text wording ambiguous); chimney positions approximate; infilled north windows shown as bricked panels with stone sills.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
