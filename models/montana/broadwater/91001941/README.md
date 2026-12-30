---
nrhp_ref: '91001941'
nrhp_refs_all:
- '91001941'
name: State Bank of Townsend
state: montana
county: Broadwater
county_slug: broadwater
city: Townsend
address: 400 Broadway
gers_id: ff9bb03c-edef-4dd8-a837-1af622948ef4
status: finished
publishable: true
held_reason: null
lon: -111.51716712
lat: 46.32033282
eave_height_m: 5.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001941.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001941.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001941
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91001941.py
model_file: models/montana/broadwater/models-by-gers/ff9bb03c-edef-4dd8-a837-1af622948ef4.gltf
index: models/montana/broadwater/index.yaml
anchor:
  lon: -111.51716712
  lat: 46.32033282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000649de05119e15bc0433d7d04fe2847408377a85c17e15bc06c5ace4aff2847408eee7b2f19e15bc0aaeffca2042947406f14b4241be15bc01692825d03294740649de05119e15bc0433d7d04fe284740
  bbox:
  - -111.5172817
  - 46.320252
  - -111.5170509
  - 46.320454
  index_anchor_offset_m: 2.24
---

# 91001941 — State Bank of Townsend

400 Broadway, Townsend, Broadwater County, Montana.

Status **finished**. GERS `ff9bb03c-edef-4dd8-a837-1af622948ef4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001941.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story brick bank building
- temple front format, dominated by an imposing entrance enframed by columns, pilasters and a pediment of buff colored sandstone on a base of polished Helena granite
- The northwest and southwest facades are finished with tanbrown brick and sandstone; the southeast and northeast facades are finished with common red brick
- 75 feet of frontage on the busy street corner of Broadway and Cedar Streets
- The average depth of the building from Broadway Street is 134 feet
- The roof is flat, constructed of wooden rafters and sheathing covered by tar and gravel

## Gaps

- MISMATCH FLAGGED: text says 'main entrance is located on the northeast elevation' but photo captions + images put the temple front/entrance on the NW elevation and the building 'oriented northwest toward Broadway'. Modeled per photos/captions.
- Footprint is only the historic ~10.2x20.0m block; 1978 single-story addition/autobank (NE+NW frontage) is outside the footprint and not modeled. Text 75ft frontage/134ft depth/3,200sqft include addition - do not read footprint as whole complex.
- NRHP point is 1,099m from footprint in match data (exact address 6.5m, name similarity 1.00): join rests on address+name, NRHP locator point appears erroneous - flagged for coordinator.
- Single wall material in glTF: tan-brown brick used throughout; red-brick NE/SE distinction recorded here, not color-split. NE lower wall (behind addition) modeled plain with upper windows inferred; chimney from text/photo.
- No Overture height; parapet 7.6m/pediment 8.9m inferred from 22ft foyer + photo proportions. Eagle/sign lettering not modeled (no photo textures).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
