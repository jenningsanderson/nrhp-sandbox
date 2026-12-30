---
nrhp_ref: '81000342'
nrhp_refs_all:
- '81000342'
name: Reese Creek School
state: montana
county: Gallatin
county_slug: gallatin
city: Belgrade
address: NE of Belgrade
gers_id: 97b650fc-683d-442c-950d-b1b2fee2aac0
status: finished
publishable: true
held_reason: null
lon: -111.08000348
lat: 45.8757598
eave_height_m: 3.7
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000342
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
source_script: pipeline/manual/81000342.py
model_file: models/montana/gallatin/models-by-gers/97b650fc-683d-442c-950d-b1b2fee2aac0.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.08000348
  lat: 45.8757598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1.json
  footprint_wkb_hex: 010300000001000000050000009742d6091ec55bc035c3578517f04640bbbc94151ec55bc0ce05e4011bf04640b4f688e21fc55bc0ab8b25f61af04640907ccad61fc55bc01249997917f046409742d6091ec55bc035c3578517f04640
  bbox:
  - -111.0800711
  - 45.8757164
  - -111.0799584
  - 45.8758242
  index_anchor_offset_m: 1.45
---

# 81000342 — Reese Creek School

NE of Belgrade, Belgrade, Gallatin County, Montana.

Status **finished**. GERS `97b650fc-683d-442c-950d-b1b2fee2aac0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000342.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive point-offset reassignment; community-center place convergence strong
- Cupola glazing simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000342 Reese Creek School — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS 97b650fc-683d-442c-950d-b1b2fee2aac0 assumptive=True tier C distanceM 123.8
Evidence: Nearest 53be3da9 (123m, 167m2) rejected: place Touch of Health inside, business/house; Reassigned 97b650fc (124m, 100.9m2 8.7x12.0, contains 13685 Springhill Rd, place Reese Creek Community Center 26.9m): name/use convergence with text community center. Assumptive point offset

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000342.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000342.pdf (cache conflation/tierc-t2/cache/81000342-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 3.5, 'footprintFit': 3.5} mean 3.7. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive point-offset reassignment; community-center place convergence strong
- Cupola glazing simplified

Result: finished models/montana/gallatin/models-by-gers/97b650fc-683d-442c-950d-b1b2fee2aac0.gltf bytes=38844 sha256=8d984370cae561d91cbe293e3199f2db7e45c46dee694091987a369ebca5f3b4
