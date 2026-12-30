---
nrhp_ref: '83001060'
nrhp_refs_all:
- '83001060'
name: Granite Park Chalet
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Glacier National Park
gers_id: 0a640338-fc73-4545-bf27-a7fc23068dfa
status: finished
publishable: true
held_reason: null
lon: -113.77238952307692
lat: 48.770866899999994
eave_height_m: 5.92
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001060
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001060.py
model_file: models/montana/flathead/models-by-gers/0a640338-fc73-4545-bf27-a7fc23068dfa.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.77238952307692
  lat: 48.770866899999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d0000007a6ddb9c6f715cc02ae27492ad6248407e3be4c171715cc0f664598baa624840cdf56c0c70715cc0b6f1cc70a86248402c465d6b6f715cc08154d4aaa7624840e69fcf366d715cc0d246bfc7aa6248403914f4cd6c715cc025fd625bab62484033c74d686d715cc01fdece19ac624840da1f28b76d715cc0fbed467aac6248402187d2286e715cc05b3e37d9ab624840a95038166f715cc0adac23fdac624840eb9e86b96e715cc0606b0080ad624840df1edf396f715cc0ad1cb51dae6248407a6ddb9c6f715cc02ae27492ad624840
  bbox:
  - -113.7725682
  - 48.7707418
  - -113.7722659
  - 48.7709386
  index_anchor_offset_m: 2.87
---

# 83001060 — Granite Park Chalet

Glacier National Park, West Glacier, Flathead County, Montana.

Status **finished**. GERS `0a640338-fc73-4545-bf27-a7fc23068dfa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001060.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- main building is constructed of native stone and logs. It is a two-story structure, 48' X 36', with a gabled roof, and 12' X 12', one-story, shed roofed storeroom ell
- second floor is constructed of single span Douglas fir log joists, approximately 2 feet on center, which extend through the masonry walls to form front and rear balconies providing access to the eight second floor guests' rooms
- Casement sash is provided to each room by single or double 4 over 4, swinging windows
- cedar shingled roof is constructed of pole rafters and 1" decking
- south-facing position on a knoll in a subalpine meadowland
- Building No. 799, the Granite Park Chalet Dormitory was built in 1913

## Gaps

- 48x36 ft read as 48-ft gable width (front/rear balconies serving 4+4 rooms, photo openings) x 36-ft depth; footprint outline ~14x14 m rotated includes balconies/wide eaves, so stone block is inset from footprint edges.
- Ell placed on SE side at rear (photo p.1 side view + p.3 rear view); exact ell junction inferred. NW side fenestration inferred (no clear photo); front/rear lower openings from photos pp.3,5,19 with counts approximate behind balcony posts/rails.
- Dormitory (Bldg 799) and comfort station are separate buildings ~100 ft away, outside this footprint: not modeled, flagged.
- ML height 5.92 m rejected; eave 6.2 m / ridge 9.6 m / chimney 10.4 m inferred from photo proportions. Stone/log/cedar colors from text + B/W photos.
- Photo captions' compass directions are inconsistent with a SW-facing gable front (e.g. p.5 'front view looking east'); orientation taken from footprint rotation + south-facing text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
