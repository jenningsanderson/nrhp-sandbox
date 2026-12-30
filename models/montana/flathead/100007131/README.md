---
nrhp_ref: '100007131'
nrhp_refs_all:
- '100007131'
name: Kruse, Billy, Cabin
state: montana
county: Flathead
county_slug: flathead
city: Polebridge
address: 15920 North Fork Rd.
gers_id: b0ed7afa-fa8c-4f70-b2b7-f19bee9ace50
status: finished
publishable: true
held_reason: null
lon: -114.45508380000001
lat: 48.9437816
eave_height_m: 3.08
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007131
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: ML footprint 21.9x17.6m is ~12x the cabin area (16x18ft = 4.9x5.5m + lean-to).
    Model is evidence form centered on footprint centroid, ridge along ML long axis; exact siting/orientation
    unverified.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100007131.py
model_file: models/montana/flathead/models-by-gers/b0ed7afa-fa8c-4f70-b2b7-f19bee9ace50.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.45508380000001
  lat: 48.9437816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000f5108dee209d5cc0b6d8edb3ca78484015ac71361d9d5cc009ff2268cc784840de1caed51e9d5cc03b70ce88d2784840bf81c98d229d5cc0e94999d4d0784840f5108dee209d5cc0b6d8edb3ca784840
  bbox:
  - -114.455234
  - 48.943686
  - -114.454908
  - 48.943925
  index_anchor_offset_m: 2.8
---

# 100007131 — Kruse, Billy, Cabin

15920 North Fork Rd., Polebridge, Flathead County, Montana.

Status **finished**. GERS `b0ed7afa-fa8c-4f70-b2b7-f19bee9ace50`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007131.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-pen cabin was constructed from locally available timber and boasts a small log addition that displays well-crafted square notching (Whitefish Pilot, summarizing nomination)
- entry occurs on an eave wall, an uncommon location for many of the cabins in the North Fork area
- original 16-by-18-foot cabin is built of hand-peeled larch logs stacked 13 high on the gable ends
- 8-foot ceilings on the main floor, with a sturdy staircase leading to the second floor
- well-chinked walls and steep gables (Historic Montana)
- Photo: dark horizontal logs, protruding square-notched corners, board gable with attic window, steep corrugated-metal roof, stovepipe, screened lean-to addition beside eave door

## Footprint mismatch

MAJOR: ML footprint 21.9x17.6m is ~12x the cabin area (16x18ft = 4.9x5.5m + lean-to). Model is evidence form centered on footprint centroid, ridge along ML long axis; exact siting/orientation unverified.

## Gaps

- NPS Text and Photos PDFs both not digitized (1965-byte placeholder PNG); sculpted from nomination summary in Whitefish Pilot/Historic Montana + Historic Montana photo, NOT nomination Section 7
- MAJOR footprint mismatch (see footprintMismatch); ridge orientation along ML long axis (109deg) is inferred, unverified
- Lean-to addition dimensions/screening from single photo; nomination calls it a small log addition - screened porch form may be later alteration
- South eave windows and east gable window inferred (unseen); eave 2.9/ridge 5.5m by 8-ft ceiling + photo pitch, Overture ML 3.08m rejected as total
- Private property, location approximate per Historic Montana

## Judge / review summary

_No judge/review summary recorded in index.yaml._
