---
nrhp_ref: '86003692'
nrhp_refs_all:
- '86003692'
name: Lower Logging Lake Snowshoe Cabin and Boathouse
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Near foot of Logging Lake
gers_id: d2339c96-6ef7-466b-9940-232065a899a0
status: finished
publishable: true
held_reason: null
lon: -108.12962424199998
lat: 48.740529611000056
eave_height_m: 2.6
total_height_m: 4.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003692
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
source_script: pipeline/manual/86003692.py
model_file: models/montana/flathead/models-by-gers/d2339c96-6ef7-466b-9940-232065a899a0.gltf
index: models/montana/flathead/index.yaml
---

# 86003692 — Lower Logging Lake Snowshoe Cabin and Boathouse

Near foot of Logging Lake, West Glacier, Flathead County, Montana.

Status **finished**. GERS `d2339c96-6ef7-466b-9940-232065a899a0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003692.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Boathouse contributing not modeled
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86003692 Lower Logging Lake Snowshoe Cabin and Boathouse — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS d2339c96-6ef7-466b-9940-232065a899a0 assumptive=True tier N distanceM 6.3
Evidence: Queue lon -108.13 is UTM zone mislabel: nomination UTM 12/711080/5402370 easting is zone-11 (Bowman/Logging Lake are W of -114); corrected point -114.130,48.741 (zone-11 conversion -114.129,48.739); At corrected point d2339c96 (6.3m, 67m2) named Patrol Cabin accepted; aa3798fd Boat House (18.2m, 16.4m2) is contributing boathouse, rejected for cabin entry, pair confirms identity

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003692.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003692.pdf (cache conflation/tierc-t1/cache/86003692-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 4, 'footprintFit': 3.5} mean 3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Boathouse contributing not modeled
- Colours from B/W photos

Result: finished models/montana/flathead/models-by-gers/d2339c96-6ef7-466b-9940-232065a899a0.gltf bytes=29914 sha256=a7f7906b9aa2694440e3cce78e04b3620cde31f05fbd3b73d5d8bbe1896d416c
