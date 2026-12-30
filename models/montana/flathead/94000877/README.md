---
nrhp_ref: '94000877'
nrhp_refs_all:
- '94000877'
name: Continental Oil Company Filling Station
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 35 First Ave. N.
gers_id: 16912760-fe3b-4e74-847e-8563b27576fc
status: finished
publishable: true
held_reason: null
lon: -114.311675
lat: 48.19830974
eave_height_m: 3.05
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000877.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000877.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000877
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
source_script: pipeline/manual/94000877.py
model_file: models/montana/flathead/models-by-gers/16912760-fe3b-4e74-847e-8563b27576fc.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.311675
  lat: 48.19830974
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/flathead-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000cbb84ec8f3935cc009b254cd6219484024326255f3935cc08d26176360194840cc96ac8af0935cc016f07c506119484055bfd2f9f0935cc062f71dc363194840cbb84ec8f3935cc009b254cd62194840
  bbox:
  - -114.3117543
  - 48.198254
  - -114.3115565
  - 48.198357
  index_anchor_offset_m: 38.49
---

# 94000877 — Continental Oil Company Filling Station

35 First Ave. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `16912760-fe3b-4e74-847e-8563b27576fc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000877.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- CONOCO letter outline modeled as band only, no lettering
- North elevation fenestration inferred; brick colour from B/W photos
- Cross-gable/main-roof valley simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94000877 Continental Oil Company Filling Station — REVIEW (Flathead churn 2026-12-28)**

Match: matched GERS 16912760-fe3b-4e74-847e-8563b27576fc assumptive=True tier B distanceM 31.42 areaM2 111.3
Evidence: Nearest 92f201b6 (11.8m, 1491.4m2 merged commercial block, contains 111 1st Avenue East) rejected: oversize/merged, wrong address, not a cottage filling station; bfb6dd07 (20.8m, 873.6m2, contains 34/38 1st Avenue East) rejected: oversize commercial block, wrong address number; Reassigned 16912760 (31.4m, 111.3m2 commercial/retail, h3.43): contains exact address 35 1st Avenue East (NRHP 35 First Avenue North; narrative places station on 1st Avenue East corridor), cottage-scale footprint fits Tudor Revival station photos

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000877.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000877.pdf (cache conflation/flathead-churn/cache/94000877-*.pdf, text read, photos viewed)

### Iterations
- render1 S view: cross-gable swallowed by main roof, diagonal siding solid, CONOCO band + attic window hidden
- render2 cross-gable ridge raised, band lowered, diagonal boards widened (read as vertical stripes)
- render3 JUDGE same-agent: true elevation diagonal quads, band visible, attic window moved proud of gable plane

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 4, 'features': 4, 'materials': 3.5, 'footprintFit': 3.5} mean 3.7. Footprint-fit >=2.5 required to publish; Schoenberger held at 2.

### Gaps
- CONOCO letter outline modeled as band only, no lettering
- North elevation fenestration inferred; brick colour from B/W photos
- Cross-gable/main-roof valley simplified

Result: finished models/montana/flathead/models-by-gers/16912760-fe3b-4e74-847e-8563b27576fc.gltf bytes=63299 sha256=4797c0fae57044b913c39224f5eb3ac43469fdf897c6ee3b4c532d088b6adce9

### Independent critical judge (separate agent, 2026-12-28)
Re-read nomination cache text + viewed photo pages + render3. Scores /5 post-fix: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.0, 'footprintFit': 3.5} mean 3.40. INDEP JUDGE render4: cross-gable projected further south + ridge 6.55->7.05m (was swallowed by main roof); front openings/CONOCO band/attic slit moved to projected face. Chevron diagonal attempt removed (diamond lattice).
Render: render4
