---
nrhp_ref: '82003167'
nrhp_refs_all:
- '82003167'
name: Crail Ranch Buildings
state: montana
county: Gallatin
county_slug: gallatin
city: Gallatin Gateway
address: Meadow Village
gers_id: b02963a9-c090-4baa-8559-db3501a42edb
status: finished
publishable: true
held_reason: null
lon: -111.29555899999997
lat: 45.2692887
eave_height_m: 2.95
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003167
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
source_script: pipeline/manual/82003167.py
model_file: models/montana/gallatin/models-by-gers/b02963a9-c090-4baa-8559-db3501a42edb.gltf
index: models/montana/gallatin/index.yaml
---

# 82003167 — Crail Ranch Buildings

Meadow Village, Gallatin Gateway, Gallatin County, Montana.

Status **finished**. GERS `b02963a9-c090-4baa-8559-db3501a42edb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003167.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive size/site reassignment in corrected envelope; verify main house vs other cabins
- Older 12x16 cabin contributing building not modeled (no defensible separate footprint)
- Lean-to merged into footprint, not read separately

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003167 Crail Ranch Buildings — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)**

Match: matched GERS b02963a9-c090-4baa-8559-db3501a42edb assumptive=True tier C distanceM 77.8
Evidence: Queue point 1.9km W of museum site (2110 Spotted Elk); nearest 43199d06 cabin-scale 27.5m2 there rejected wrong site; Corrected +1km envelope at museum coords: museum place inside 2c16562e (517.5m2, Crail Ranch Dr condos) rejected merged condos; Reassigned b02963a9 (78m from museum coords, 68.5m2 12.2x5.9): only small long rectangle near museum, dims = 38x17ft main + N lean-to. Assumptive

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003167.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003167.pdf (cache conflation/tierc-t2/cache/82003167-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 3.5} mean 3.7. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive size/site reassignment in corrected envelope; verify main house vs other cabins
- Older 12x16 cabin contributing building not modeled (no defensible separate footprint)
- Lean-to merged into footprint, not read separately

Result: finished models/montana/gallatin/models-by-gers/b02963a9-c090-4baa-8559-db3501a42edb.gltf bytes=48045 sha256=f1ebbc95d62c0c0441a5e7271606a6129756cd62e4d7e6dbc93bf1f4579e0608
