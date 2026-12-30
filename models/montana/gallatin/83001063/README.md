---
nrhp_ref: '83001063'
nrhp_refs_all:
- '83001063'
name: Bozeman National Fish Hatchery
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 4050 Bridger Canyon Rd.
gers_id: 456c7b5a-4c07-460f-8112-227f54caeade
status: finished
publishable: true
held_reason: null
lon: -110.97879558
lat: 45.70571872000001
eave_height_m: 5.5
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001063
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
source_script: pipeline/manual/83001063.py
model_file: models/montana/gallatin/models-by-gers/456c7b5a-4c07-460f-8112-227f54caeade.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -110.97879558
  lat: 45.70571872000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000d076f123a3be5bc08dd5e6ff55da464069d086b2a6be5bc0fe48111956da464069e78fc4a6be5bc09ad18f8653da4640be501b30a3be5bc04caa115553da4640d076f123a3be5bc08dd5e6ff55da4640
  bbox:
  - -110.9789287
  - 45.7056681
  - -110.9787073
  - 45.7057525
  index_anchor_offset_m: 1.87
---

# 83001063 — Bozeman National Fish Hatchery

4050 Bridger Canyon Rd., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `456c7b5a-4c07-460f-8112-227f54caeade`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive reassignment 786m N of queue point; verify superintendent house identity in field/OSM
- Bath cottage contributing building not modeled (no defensible separate footprint)
- Veranda U-wrap simplified to E porch; colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83001063 Bozeman National Fish Hatchery — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS 456c7b5a-4c07-460f-8112-227f54caeade assumptive=True tier C distanceM 786.4
Evidence: No building within 555m of queue point; hatchery cluster 600-950m N. Nearest 858b52a6 (324.5m2, contains 9850 Fish Hatchery Rd) and c13811f9 (390.3m2, 9900 Fish Hatchery Rd) rejected oversize hatchery buildings; Reassigned 456c7b5a (786m, 150.7m2 17.2x9.4 E-W, h7.1, contains 4054 Bridger Canyon Rd vs nomination 4050): E-W extent = rear 12x20 addition + 24x30 main + E veranda merged, height 2-story. Assumptive; 1f18e689 (70.6m2) and fa01a93c (66.7m2, h4.6) house-size rejected: no address, S of complex, height too low/no height for 2-story house; 18a151ae (205m2, 4056 Bridger Canyon, MOSS place) rejected oversize long bar

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001063.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001063.pdf (cache conflation/tierc-t2/cache/83001063-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive reassignment 786m N of queue point; verify superintendent house identity in field/OSM
- Bath cottage contributing building not modeled (no defensible separate footprint)
- Veranda U-wrap simplified to E porch; colours from B/W photos

Result: finished models/montana/gallatin/models-by-gers/456c7b5a-4c07-460f-8112-227f54caeade.gltf bytes=59653 sha256=03ccd98a59875c0eb4ce6b088ad277f6579c32d9f237b6856becf6f3e6927f87
