---
nrhp_ref: '86000891'
nrhp_refs_all:
- '86000891'
name: Southern Hotel
state: montana
county: Carbon
county_slug: carbon
city: Joliet
address: Main St.
gers_id: 7866c7ba-23a3-4950-8ed5-3b61450d99da
status: finished
publishable: true
held_reason: null
lon: -108.969905
lat: 45.4844062
eave_height_m: 7.0
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000891.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000891.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000891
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
source_script: pipeline/manual/86000891.py
model_file: models/montana/carbon/models-by-gers/7866c7ba-23a3-4950-8ed5-3b61450d99da.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.969905
  lat: 45.4844062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 0103000000010000000500000051c1e105113e5bc04b0169ff03be4640005471e3163e5bc0185c7347ffbd464054e23ac6153e5bc08b37328ffcbd4640a54fabe80f3e5bc0bedc274701be464051c1e105113e5bc04b0169ff03be4640
  bbox:
  - -108.970147
  - 45.48427
  - -108.969721
  - 45.484497
  index_anchor_offset_m: 22.8
---

# 86000891 — Southern Hotel

Main St., Joliet, Carbon County, Montana.

Status **finished**. GERS `7866c7ba-23a3-4950-8ed5-3b61450d99da`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000891.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint merges hotel+garage/additions
- Sign panel blank no lettering
- Colours B/W

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000891 Southern Hotel — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS 7866c7ba-23a3-4950-8ed5-3b61450d99da assumptive=True tier X distanceM 18.19
Evidence: 7866c7ba (18m,343m2,202 S Main) accepted assumptive SE Main/Central long block hotel+garage merged; fbcc165d rejected claimed Fire Hall 86000884/Town Hall; 3eede15b/dfc6c75a N-side Central rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000891.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000891.pdf (cache conflation/tierc-t4/cache/86000891-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Footprint merges hotel+garage/additions
- Sign panel blank no lettering
- Colours B/W

Result: finished models/montana/carbon/models-by-gers/7866c7ba-23a3-4950-8ed5-3b61450d99da.gltf bytes=115970 sha256=bef6568c33870bba6f9e4e2de74ec7c49fe21aa4c0ec37b83df13988958123ad
