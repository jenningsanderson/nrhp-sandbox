---
nrhp_ref: '88001096'
nrhp_refs_all:
- '88001096'
name: Walsh's, Johnnie, Guest Lodge
state: montana
county: Flathead
county_slug: flathead
city: Big Prairie
address: Glacier National Park
gers_id: f471e45e-b9a2-4d1a-9ce4-b7c4369b159f
status: finished
publishable: true
held_reason: null
lon: -114.31824758
lat: 48.80418356
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001096
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001096.py
model_file: models/montana/flathead/models-by-gers/f471e45e-b9a2-4d1a-9ce4-b7c4369b159f.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31824758
  lat: 48.80418356
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t1/phase1.json
  footprint_wkb_hex: 01030000000100000005000000466348a95f945cc03df3cd91f06648406add06b55f945cc0c83e6df9ed6648401200d2ed5b945cc003cde7dced664840ef8513e25b945cc079814875f0664840466348a95f945cc03df3cd91f0664840
  bbox:
  - -114.3183415
  - 48.804134
  - -114.3181081
  - 48.8042166
  index_anchor_offset_m: 45.61
---

# 88001096 — Walsh's, Johnnie, Guest Lodge

Glacier National Park, Big Prairie, Flathead County, Montana.

Status **finished**. GERS `f471e45e-b9a2-4d1a-9ce4-b7c4369b159f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001096.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint length merges lodge+deck/screen room; dormer junctions simplified
- Log privy contributing not modeled
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001096 Walsh's, Johnnie, Guest Lodge — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS f471e45e-b9a2-4d1a-9ce4-b7c4369b159f assumptive=True tier C distanceM 38.73
Evidence: Nearest f471e45e (38.7m, 149.4m2, 17.5x9.9m) accepted assumptive: 10285 Inside North Fork Road at edge, width matches 30ft lodge, length merges lodge+1980 E screen room/deck; 116c7f83 (43m, 5.4m2) rejected: privy/outbuilding scale; d238444c/5ab222d2 (211/224m, contains 10415 Inside North Fork Rd) rejected: separate inholding N

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001096.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001096.pdf (cache conflation/tierc-t1/cache/88001096-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Footprint length merges lodge+deck/screen room; dormer junctions simplified
- Log privy contributing not modeled
- Colours from B/W photos

Result: finished models/montana/flathead/models-by-gers/f471e45e-b9a2-4d1a-9ce4-b7c4369b159f.gltf bytes=100198 sha256=a07451a771771e440d9bdc1ce44d85905edc932260282ef649a58232195868c8
