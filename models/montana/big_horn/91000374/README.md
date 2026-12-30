---
nrhp_ref: '91000374'
nrhp_refs_all:
- '91000374'
name: Eder, Charles S., House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 416 W. Third St.
gers_id: 0fdda678-7466-4b1a-85fa-10ea1d2ed626
status: finished
publishable: true
held_reason: null
lon: -107.61290841818182
lat: 45.73112790909091
eave_height_m: 3.55
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000374
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 4
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000374.py
model_file: models/montana/big_horn/models-by-gers/0fdda678-7466-4b1a-85fa-10ea1d2ed626.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.61290841818182
  lat: 45.73112790909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000004da48f543ae75ac01aa54bff92dd46402ba6d24f38e75ac020d84c1993dd4640a83ae46638e75ac0000f56ad96dd4640c5950e3139e75ac0061445a396dd464000529b3839e75ac0598231c797dd46402a58e36c3ae75ac0e20918b897dd4640ee9b56653ae75ac08f9b2b9496dd4640beb8f9eb3ae75ac0e99e758d96dd4640ee3c96e33ae75ac06c83c94395dd4640fabc3d633ae75ac013807f4a95dd46404da48f543ae75ac01aa54bff92dd4640
  bbox:
  - -107.6129713
  - 45.7310485
  - -107.612812
  - 45.7311944
  index_anchor_offset_m: 41.52
---

# 91000374 — Eder, Charles S., House

416 W. Third St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `0fdda678-7466-4b1a-85fa-10ea1d2ed626`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000374.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- ML footprint N front narrower than photo triple-window facade; front windows compressed
- Intersecting roof simplified to two prisms
- Colours inferred from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000374 Eder, Charles S., House — REVIEW (Big Horn churn 2026-12-28)**

Match: matched GERS 0fdda678-7466-4b1a-85fa-10ea1d2ed626 assumptive=True tier B distanceM 33.72
Evidence: Nearest 9adba5ae (12.63m) rejected: no address inside, 416 address 18.1m away, 13.5x10.7m front wider than sides contradicts text (sides longer than front); 24b5f608 (15.62m) rejected: contains 224 North Crawford Avenue; Reassigned 0fdda678 (33.72m from offset NRHP point): exact 416 3rd Street West address point 0.2m from footprint edge; 12.0x16.0m sides-longer-than-front + east sunroom projection matches Section 7

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000374.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000374.pdf (cache conflation/big-horn-churn/cache/91000374-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 NE view, sunroom full-length dark band, chimneys too tall
- render2 sunroom shortened+mullions (zebra), chimneys lowered, ridge lowered
- render3 JUDGE same-agent: sunroom mullions thinned/spaced, glass lightened, brick colour restored after comment ate assignment

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 4, 'materials': 3.5, 'footprintFit': 3} mean 3.4. Footprint-fit >=2.5 required to publish; jail held at 1.

### Gaps
- ML footprint N front narrower than photo triple-window facade; front windows compressed
- Intersecting roof simplified to two prisms
- Colours inferred from B/W photos

Result: finished models/montana/big_horn/models-by-gers/0fdda678-7466-4b1a-85fa-10ea1d2ed626.gltf bytes=103680 sha256=483101ecd313abcab573b5e86728286c84bc267f6b54842f936e3cd02b6c8f72

### Independent critical judge (separate agent, did not sculpt) — 2026-12-28
Re-read Section 7 (cache conflation/big-horn-churn/cache/91000374-Text.pdf), re-viewed nomination photo page(s) vs render3, checked footprint/candidates in phase1.json.
Scores /5 (post-fix): {'massingRoof': 3.0, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 2.5} mean 3.20. Footprint-fit 2.5 (>=2.5, publishable; demote only if <2.5).
Largest discrepancy: N front had 3 single windows vs Section 7 triple windows flanking vestibule; E sunroom dark glass + thick white zebra mullions vs photo pale 6/1 glazing. Footprint borderline: T-shaped ML polygon, N front only 5.7m, sunroom strip over-long, area 149m2 — but exact 416 address 0.2m from edge, sides-longer-than-front and E sunroom projection converge, so footprintFit=2.5 (not <2.5, no demotion).
Fix: two compressed triple-window groups flanking vestibule, sunroom glazing lightened with 10 thin dark mullions + horizontal rail. Render: render4 (render3 pre-existed as sculptor same-agent judge, so independent iteration is render4; iterations=4).
Result: finished models/montana/big_horn/models-by-gers/0fdda678-7466-4b1a-85fa-10ea1d2ed626.gltf bytes=119381 sha256=2b0e2a38e65f853e8e39155bd63929dd359193d299227ba2a11855f42503f6e7 reviewer=independent (also in glTF node extras).
