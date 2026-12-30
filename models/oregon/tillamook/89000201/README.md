---
nrhp_ref: '89000201'
nrhp_refs_all:
- '89000201'
name: US Naval Air Station Dirigible Hangar B
state: oregon
county: Tillamook
county_slug: tillamook
city: Tillamook
address: Off US 101 2.5 mi. SE of Tillamook
gers_id: e2b21f4a-b431-4852-bbb6-90aafb873712
status: finished
publishable: true
held_reason: null
lon: -123.8047976
lat: 45.4203621
eave_height_m: 36.6
total_height_m: 53.44
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000201
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable** (held preserved: false). independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000201.py
model_file: models/oregon/tillamook/models-by-gers/e2b21f4a-b431-4852-bbb6-90aafb873712.gltf
index: models/oregon/tillamook/index.yaml
---

# 89000201 — US Naval Air Station Dirigible Hangar B

Off US 101 2.5 mi. SE of Tillamook, Tillamook, Tillamook County, Oregon.

Status **finished**. GERS `e2b21f4a-b431-4852-bbb6-90aafb873712`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000201.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Door height 120ft from substitute, not in nomination text read; arch profile estimated
- Contributing=2 but footprint Hangar B alone (A burned); ribs simplified from 51; modern rust weathering not modelled

## Judge / review summary

Review verdicts: Verdict: **publishable** (held preserved: false). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000201 US Naval Air Station Dirigible Hangar B, Tillamook — REVIEW**

Status: **publishable**

Evidence: Substitute (no cache nomination; NOT nomination-photo-reviewed): SAH Archipedia + museum specs read (1072x296x192ft, 51 catenary arches, six 120ft doors, pocket enclosures), exterior photo viewed (rust shell, grey doors, pocket beam, side annex).

Iteration (render1 -> render2, vs substitute photo): Render1 end-on with over-strong rib grid; changed azimuth to SE shell+NE doors, fainted ribs, narrowed monitor. Render2 matches photo massing.

Gaps/held: Arch profile estimated; ribs simplified from 51; queue contributing=2 but footprint is Hangar B alone. No cached nomination Text/Photos in conflation/oregon/cache for this ref and NPS not fetched per instruction; substitute sources labelled in metadata materials. 

Script: `pipeline/manual/89000201.py` · Renders: render1, render2

### Independent review (iteration 3)

Verdict: **publishable** (held preserved: false).

Evidence: Nomination Text read (1050x296.5ft, 175.32ft incl monitor, egg shell, 51 arch ribs @20ft, full-length monitor, six doors in end pillars, galvanized sheeting) + Photos viewed (1943 construction views). Sculptor had missed cache.

Fixes vs render2: Height corrected 59.0->53.44m (nomination 175.32ft incl. monitor, not substitute 192ft); shell width to 296.5ft profile; roof rust-red->galvanized grey per nomination roofing; monitor top at nomination height.

Render3 viewed and checked; remaining gaps: Door height 120ft from substitute, not in nomination text read; arch profile estimated; Contributing=2 but footprint Hangar B alone (A burned); ribs simplified from 51; modern rust weathering not modelled.

Renders: render1, render2, render3
