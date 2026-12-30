---
nrhp_ref: '86003701'
nrhp_refs_all:
- '86003701'
name: Lower Park Creek Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: E side of Park Creek Trail past crossing of Fielding-Coal Creek Trail
gers_id: d214497b-5d24-4035-a8df-ffa94e8c89bb
status: finished
publishable: true
held_reason: null
lon: -113.54539208000001
lat: 48.33597578
eave_height_m: 2.6
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003701.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003701.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003701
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
source_script: pipeline/manual/86003701.py
model_file: models/montana/flathead/models-by-gers/d214497b-5d24-4035-a8df-ffa94e8c89bb.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.54539208000001
  lat: 48.33597578
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t1/phase1.json
  footprint_wkb_hex: 0103000000010000000500000072fa7abee6625cc02f3ce587002b48401f1329cde6625cc08ec81c70022b4840a6a84423e9625cc0db937659022b4840832e8617e9625cc0008a366c002b484072fa7abee6625cc02f3ce587002b4840
  bbox:
  - -113.5454796
  - 48.3359504
  - -113.5453335
  - 48.3360119
  index_anchor_offset_m: 88.9
---

# 86003701 — Lower Park Creek Patrol Cabin

E side of Park Creek Trail past crossing of Fielding-Coal Creek Trail, West Glacier, Flathead County, Montana.

Status **finished**. GERS `d214497b-5d24-4035-a8df-ffa94e8c89bb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003701.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Purlin crowns suggested, not per-log
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86003701 Lower Park Creek Patrol Cabin — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS d214497b-5d24-4035-a8df-ffa94e8c89bb assumptive=True tier C distanceM 84.28
Evidence: Only building in 1km: d214497b (84.3m, 69m2) named Patrol Cabin; length merges cabin+porch, no competing candidate

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003701.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003701.pdf (cache conflation/tierc-t1/cache/86003701-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 4, 'footprintFit': 3.5} mean 3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Purlin crowns suggested, not per-log
- Colours from B/W photos

Result: finished models/montana/flathead/models-by-gers/d214497b-5d24-4035-a8df-ffa94e8c89bb.gltf bytes=29877 sha256=d8bb2ec7e34d5e76e35707ad4c9b28238505f440e71e3b6cc488cb35b793a7de
