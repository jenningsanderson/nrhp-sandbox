---
nrhp_ref: '83001068'
nrhp_refs_all:
- '83001068'
name: Upper Madison School
state: montana
county: Gallatin
county_slug: gallatin
city: Three Forks
address: Buffalo Jump Rd.
gers_id: 39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9
status: finished
publishable: true
held_reason: null
lon: -111.47536366
lat: 45.74338506
eave_height_m: 3.5
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001068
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
source_script: pipeline/manual/83001068.py
model_file: models/montana/gallatin/models-by-gers/39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.47536366
  lat: 45.74338506
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000000371c3946dde5bc0cec06d1228df4640b68e60996dde5bc01603da0c26df464094371b866ade5bc0344a97fe25df4640e1197e816ade5bc080c7010528df46400371c3946dde5bc0cec06d1228df4640
  bbox:
  - -111.4754394
  - 45.743347
  - -111.4752506
  - 45.7434104
  index_anchor_offset_m: 1.61
---

# 83001068 — Upper Madison School

Buffalo Jump Rd., Three Forks, Gallatin County, Montana.

Status **finished**. GERS `39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Queue point 460m E; identity convergence definite
- Privies W not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83001068 Upper Madison School — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS 39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9 assumptive=True tier N distanceM 459.8
Evidence: Nearest 32c23a48/d2c7ce11 (348/360m, 10900 Buffalo Jump Rd) rejected farm cluster; Reassigned 39ab8cd8 (460m W, 100.2m2 14.7x7.1, CONTAINS 10975 Buffalo Jump Rd, place Old Madisson Valley School House 0.9m): definite name/address convergence. Queue tier N noted

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001068.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001068.pdf (cache conflation/tierc-t2/cache/83001068-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 4, 'materials': 3.5, 'footprintFit': 4} mean 3.9. Footprint-fit >=2.5 required to publish.

### Gaps
- Queue point 460m E; identity convergence definite
- Privies W not modeled

Result: finished models/montana/gallatin/models-by-gers/39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9.gltf bytes=34375 sha256=fd9af722b9d9363b5415357c03077737c14c1e7fc4198014e558459d5686dffa
