---
nrhp_ref: '73001572'
nrhp_refs_all:
- '73001572'
name: Timberline Lodge
state: oregon
county: Clackamas
county_slug: clackamas
city: Government Camp
address: 6 mi. (9.6 km) N of Government Camp in Mount Hood National Forest
gers_id: 570f18cf-3af7-4165-acfe-0541c222c0a3
status: finished
publishable: true
held_reason: null
lon: -121.7117536
lat: 45.3311076
eave_height_m: 6.6
total_height_m: 26.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001572.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001572.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001572
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/73001572.py
model_file: models/oregon/clackamas/models-by-gers/570f18cf-3af7-4165-acfe-0541c222c0a3.gltf
index: models/oregon/clackamas/index.yaml
---

# 73001572 — Timberline Lodge

6 mi. (9.6 km) N of Government Camp in Mount Hood National Forest, Government Camp, Clackamas County, Oregon.

Status **finished**. GERS `570f18cf-3af7-4165-acfe-0541c222c0a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001572.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Wing roofs are planar prisms over footprint wing envelopes (bent footprint fan would twist); chimney height scaled to photo, below literal 92ft from lowest base
- Render1: head-house cone/chimney lost against wings - hexagon raised, cone steepened, wing ridges/dormers raised

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73001572 Timberline Lodge — REVIEW**

Status: **publishable**

Evidence: Text+Photos read/viewed. 360ft, stone base, timber wings W+SE, hexagonal Head House, conical roof, six-sided stone chimney, dormers, terrace.

Iteration (render1 -> render2, vs photo): Render1 head house lost vs wings; raised hexagon/cone/chimney, wing ridges, dormers.

Gaps/held: Wing roofs planar prisms over footprint envelopes; chimney below literal 92ft from lowest base.

Script: `pipeline/manual/73001572.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Head House cone/chimney lost/flattened vs wings in render2 (AZ200).

Fix: Enlarged cone (r12.6, apex 23.6) and chimney to 25.6m toward text 92ft, raised wing ridges, AZ200->8 front elevation. Reran `python3 pipeline/manual/73001572.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **publishable**.
