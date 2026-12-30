---
nrhp_ref: '100010160'
nrhp_refs_all:
- '100010160'
name: Northern Montana College Girls Residence Hall
state: montana
county: Hill
county_slug: hill
city: Havre
address: 300 West 11th Street
gers_id: 582c5e63-bb49-474e-9805-b953652bbb0a
status: finished
publishable: true
held_reason: null
lon: -109.68703738181817
lat: 48.54206795454545
eave_height_m: 8.05
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010160
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Good fit: Overture polygon 50x12m main block + central north projection 7.7x5m
    matches entrance pavilion in photos; model follows it (near axis-aligned, small rotation ignored).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100010160.py
model_file: models/montana/hill/models-by-gers/582c5e63-bb49-474e-9805-b953652bbb0a.gltf
index: models/montana/hill/index.yaml
anchor:
  lon: -109.68703738181817
  lat: 48.54206795454545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b0000006c770fd0fd6b5bc062c90b9f6345484049145ad6fd6b5bc06a50340f604548402708686cf96b5bc09fd9bffc5f454840f5c4ce6ff36b5bc099a6bee25f454840257a19c5f26b5bc0db673ae05f4548408a9e4abcf26b5bc0c7a8216063454840edb0d359f76b5bc026df6c7363454840cf520d56f76b5bc0f02197ee6445484015585b0cf96b5bc0971e4df5644548406956b60ff96b5bc06ed3e98a634548406c770fd0fd6b5bc062c90b9f63454840
  bbox:
  - -109.687368
  - 48.5419884
  - -109.6866904
  - 48.5421435
  index_anchor_offset_m: 2.65
---

# 100010160 — Northern Montana College Girls Residence Hall

300 West 11th Street, Havre, Hill County, Montana.

Status **finished**. GERS `582c5e63-bb49-474e-9805-b953652bbb0a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010160.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- third building on campus was a girls' residence hall later named Donaldson Hall (1949)
- designed and constructed under a Public Works Administration self liquidating load fund. Furnished and occupied in 1936, it provided rooms for 116 women
- designed by prominent Havre architect Frank Bossuot
- The beautiful Collegiate Gothic style dormitory
- fireproof brick building four stories high with rooms for 110 women

## Footprint mismatch

Good fit: Overture polygon 50x12m main block + central north projection 7.7x5m matches entrance pavilion in photos; model follows it (near axis-aligned, small rotation ignored).

## Gaps

- NPS Text+Photos PDFs not digitized ('Unknown Asset' PNG both); sculpted from MSU-Northern history photos/summaries, labeled - no nomination Section 7 read
- Principal facade taken as north (footprint entrance-pavilion projection); campus/street orientation not independently verified
- Dormers/chimneys omitted (unseen in c.1930s/2004 photos); south/rear fenestration inferred regular, rear door inferred
- Heights eave 10.4/ridge 14.6/pavilion gable 15.4 by photo proportion; ML height 8.05m rejected as below eave for 3 stories over basement

## Judge / review summary

_No judge/review summary recorded in index.yaml._
