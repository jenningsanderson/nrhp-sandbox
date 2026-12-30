---
nrhp_ref: '86000365'
nrhp_refs_all:
- '86000365'
name: Skyland Camp--Bowman Lake Ranger Station
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: SW shore of Bowman Lake
gers_id: 336e7434-0c2c-4959-a067-cb957e01c9c2
status: finished
publishable: true
held_reason: null
lon: -114.20219196000001
lat: 48.8307024
eave_height_m: 3.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000365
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
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000365.py
model_file: models/montana/flathead/models-by-gers/336e7434-0c2c-4959-a067-cb957e01c9c2.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.20219196000001
  lat: 48.8307024
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t1/phase1.json
  footprint_wkb_hex: 010300000001000000050000005cf80b87ef8c5cc098c51fa0566a48407203f4b1f18c5cc021054f21576a4840baddcb7df28c5cc0653acf33516a4840a3d2e352f08c5cc0ddfa9fb2506a48405cf80b87ef8c5cc098c51fa0566a4840
  bbox:
  - -114.2023005
  - 48.8305877
  - -114.2021196
  - 48.830784
  index_anchor_offset_m: 439726.43
---

# 86000365 — Skyland Camp--Bowman Lake Ranger Station

SW shore of Bowman Lake, West Glacier, Flathead County, Montana.

Status **finished**. GERS `336e7434-0c2c-4959-a067-cb957e01c9c2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000365.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch truss simplified
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000365 Skyland Camp--Bowman Lake Ranger Station — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS 336e7434-0c2c-4959-a067-cb957e01c9c2 assumptive=True tier N distanceM 42.61
Evidence: Queue lon -108.20 UTM zone mislabel as 86003692; corrected -114.202,48.831 (zone-11 UTM 705420/5412220 = -114.201,48.829); 336e7434 (42.6m, 201.6m2) named Bowman Ranger Station, 5738 Bowman Lake Road at edge, accepted; shed/utility candidates rejected by name/size

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000365.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000365.pdf (cache conflation/tierc-t1/cache/86000365-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 3.5} mean 3.6. Footprint-fit >=2.5 required to publish.

### Gaps
- Porch truss simplified
- Colours from B/W photos

Result: finished models/montana/flathead/models-by-gers/336e7434-0c2c-4959-a067-cb957e01c9c2.gltf bytes=58130 sha256=abfabb87bf449ee4d9cd5994ce6b43aaf85f3ee089068c3ec12819bf764997f1
