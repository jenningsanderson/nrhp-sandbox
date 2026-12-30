---
nrhp_ref: '91000380'
nrhp_refs_all:
- '91000380'
name: Sullivan, James J., House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 220 W. Third St.
gers_id: ba3a2eb3-eeb2-415a-941b-2b11e08275e3
status: finished
publishable: true
held_reason: null
lon: -107.60990442857143
lat: 45.731122557142854
eave_height_m: 3.45
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000380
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
source_script: pipeline/manual/91000380.py
model_file: models/montana/big_horn/models-by-gers/ba3a2eb3-eeb2-415a-941b-2b11e08275e3.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.60990442857143
  lat: 45.731122557142854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 010300000001000000070000008ade4ec708e75ac0a859fb9694dd464096ff35c508e75ac00eddec0f94dd464050560c5707e75ac0c616821c94dd4640506d156907e75ac0acdcb01298dd464072f508da09e75ac08f67e1fc97dd464066bd18ca09e75ac0431ec18d94dd46408ade4ec708e75ac0a859fb9694dd4640
  bbox:
  - -107.6099763
  - 45.731081
  - -107.609823
  - 45.7312034
  index_anchor_offset_m: 24.1
---

# 91000380 — Sullivan, James J., House

220 W. Third St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `ba3a2eb3-eeb2-415a-941b-2b11e08275e3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000380.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch gable merges into main roof slope
- Trellises/landscaping not modeled
- Rear gambrel basement entry simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000380 Sullivan, James J., House — REVIEW (Big Horn churn 2026-12-28)**

Match: matched GERS ba3a2eb3-eeb2-415a-941b-2b11e08275e3 assumptive=True tier B distanceM 16.66
Evidence: Nearest c4ef3e49 (13.99m, 534.5m2 merged/oversize) rejected: contains 214 North Crow Avenue; Reassigned ba3a2eb3 (16.66m): contains exact address 220 3rd Street West; 11.7x13.5m footprint with SW notch

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000380.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000380.pdf (cache conflation/big-horn-churn/cache/91000380-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 NW view, chimneys too tall, W gable upper windows buried, NE chimney on dormer
- render2 chimneys lowered/moved, gable windows proud, porch mullions
- render3 JUDGE same-agent: mullions widened, roof overhang spike reduced

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3, 'features': 4, 'materials': 3.5, 'footprintFit': 3.5} mean 3.5. Footprint-fit >=2.5 required to publish; jail held at 1.

### Gaps
- Porch gable merges into main roof slope
- Trellises/landscaping not modeled
- Rear gambrel basement entry simplified

Result: finished models/montana/big_horn/models-by-gers/ba3a2eb3-eeb2-415a-941b-2b11e08275e3.gltf bytes=99685 sha256=76b3a0356c0a06853e9326381714cbc4af0021725ff796477bd1a2263a304fce

### Independent critical judge (separate agent, did not sculpt) — 2026-12-28
Re-read Section 7 (cache conflation/big-horn-churn/cache/91000380-Text.pdf), re-viewed nomination photo page(s) vs render3, checked footprint/candidates in phase1.json.
Scores /5 (post-fix): {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 4.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.40. Footprint-fit 3.0 (>=2.5, publishable; demote only if <2.5).
Largest discrepancy: NE dormer at E corner hidden behind chunky chimney, brick porch columns red slabs obscuring screen, porch gable merging into main slope, chimneys oversize caps.
Fix: NE dormer inset x3.2->2.4, porch columns 0.55->0.42m, porch gable peak 4.15->4.35, chimneys 0.8/1.0m cap ->0.62/0.8m and lowered, screen posts thinned. Render: render4 (render3 pre-existed as sculptor same-agent judge, so independent iteration is render4; iterations=4).
Result: finished models/montana/big_horn/models-by-gers/ba3a2eb3-eeb2-415a-941b-2b11e08275e3.gltf bytes=99849 sha256=8d04966532fd82cf82232ff7c17f4b4a9e0e7cc84dfb59c3525ea8982fe82108 reviewer=independent (also in glTF node extras).
