---
nrhp_ref: '92001780'
nrhp_refs_all:
- '92001780'
name: Benson, Dr. Theodore J., House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 10 N. Montana
gers_id: 8c87cf36-1754-475a-b867-fa03db2f33bc
status: finished
publishable: true
held_reason: null
lon: -108.90942141999999
lat: 45.39244176
eave_height_m: 3.05
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001780.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001780.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001780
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
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001780.py
model_file: models/montana/carbon/models-by-gers/8c87cf36-1754-475a-b867-fa03db2f33bc.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.90942141999999
  lat: 45.39244176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/carbon-churn/phase1.json
  footprint_wkb_hex: 0103000000010000000500000056760b6e353a5bc0d05499733ab24640221395b2313a5bc0a1fe0ea03ab24640998baec1313a5bc0e1fbd1263db24640cdee247d353a5bc010525cfa3cb2464056760b6e353a5bc0d05499733ab24640
  bbox:
  - -108.9095147
  - 45.3924088
  - -108.9092833
  - 45.3924912
  index_anchor_offset_m: 16.27
---

# 92001780 — Benson, Dr. Theodore J., House

10 N. Montana, Fromberg, Carbon County, Montana.

Status **finished**. GERS `8c87cf36-1754-475a-b867-fa03db2f33bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001780.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Barn/garage W end lot (c2e946f3) contributing, separate footprint not modeled
- Footprint merges porch+main+rear additions; zone splits inferred from text/photo
- Address point inside is 12 Montana Ave N vs listed 10 N Montana (assumptive flagged)
- Colours from B/W photos + text materials

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001780 Benson, Dr. Theodore J., House — REVIEW (Carbon churn 2026-12-28)**

Match: matched GERS 8c87cf36-1754-475a-b867-fa03db2f33bc assumptive=True tier B distanceM 9.58
Evidence: Nearest 8c87cf36 (9.58m, 153.0m2, 18.3x9.6m E-W rectangle) accepted assumptive: contains 12 Montana Avenue North (listed 10 N. Montana - adjacent/renumbered address point inside footprint), east end toward N Montana Ave which house faces east onto; long E-W plan = enclosed east porch + main block + west rear additions merged; 2b133bd1 (11.23m, 85.3m2, SE) rejected: south of house lot, site of moved doctor's office / other building, no Montana Ave address inside; c2e946f3 (12.56m, 51.2m2, W) identified as contributing barn/garage at west end of lot by alley (text) - separate footprint, not modeled, not the house; a3f2ddab / 2d119131 rejected: already claimed in index (92001783 / 92001781 Fromberg Methodist-Episcopal Church, contains 14 Montana Avenue North + church place inside)

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001780.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001780.pdf (cache conflation/carbon-churn/cache/92001780-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 NE view, gambrel-end fan bottom hole (white triangle), N chimney through dormer oversized, porch/rear roof slabs
- render2 fan closed, low-hip porch + N rear hip, chimneys moved to N-wall W end + W wall
- render3 JUDGE same-agent: N chimney slimmed/lowered; gambrel+dormers+enclosed porch match E/S photos

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 4, 'materials': 3.5, 'footprintFit': 3.5} mean 3.7. Footprint-fit >=2.5 required to publish; Wool held at 1.

### Gaps
- Barn/garage W end lot (c2e946f3) contributing, separate footprint not modeled
- Footprint merges porch+main+rear additions; zone splits inferred from text/photo
- Address point inside is 12 Montana Ave N vs listed 10 N Montana (assumptive flagged)
- Colours from B/W photos + text materials

Result: finished models/montana/carbon/models-by-gers/8c87cf36-1754-475a-b867-fa03db2f33bc.gltf bytes=91324 sha256=a87c19722612cf964726b51df8cf1a64532886b32ddc45c696d9e83a40a5f7fb

### Independent critical judge (separate agent, 2026-12-28)
Re-read nomination cache text + viewed photo pages + render3. Scores /5 post-fix: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.50. INDEP JUDGE render4: brick chimneys slimmed/lowered with stone caps (were red towers); dormer lights 4->3/side per south photo. Photo caption confirms 12 Montana Ave = address inside footprint.
Render: render4
