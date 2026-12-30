---
nrhp_ref: 03001186
nrhp_refs_all:
- 03001186
name: St. Johns Signal Tower Gas Station
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 8302 N. Lombard St.
gers_id: e6413ca8-3310-420a-a360-1d492db0de27
status: finished
publishable: true
held_reason: null
lon: -122.75230174000001
lat: 45.58920824
eave_height_m: 4.27
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001186
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable, not held. independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/03001186.py
model_file: models/oregon/multnomah/models-by-gers/e6413ca8-3310-420a-a360-1d492db0de27.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.75230174000001
  lat: 45.58920824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a0000002ee983c025b05ec0d5230d6e6bcb4640f2b391eb26b05ec02203d42f6ccb46405dda159f27b05ec065123f106acb4640ecc8474126b05ec06b03c12d69cb46401690acb225b05ec06a2b9bde6acb4640c951256f25b05ec0b295e1896acb4640cfe3e60a25b05ec0a68b039e6acb4640dcab45fa23b05ec052b5824b6ccb4640297403aa24b05ec07b489d256dcb46402ee983c025b05ec0d5230d6e6bcb4640
  bbox:
  - -122.7524183
  - 45.5891473
  - -122.7521959
  - 45.5892684
  index_anchor_offset_m: 1.29
---

# 03001186 — St. Johns Signal Tower Gas Station

8302 N. Lombard St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e6413ca8-3310-420a-a360-1d492db0de27`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001186.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Canopy/pump island added from text dims (absent footprint); tower total estimated office+tiers+13ft; Overture height4.0 is lube roof only
- SIGNAL lettering as orange blocks, no text geometry

## Judge / review summary

Review verdicts: Verdict: publishable, not held. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03001186 St. Johns Signal Tower Gas Station, Portland — manual review**

Sources: Text S7 detailed + Photos pp1/3/5 viewed (cream octagon glass office, canopy, narrow tower, garage).

Iteration: Render1 canopy pole/island detached, garage door solid green, flat-roof fan: canopy shortened, pole/island under outer edge, garage cream+glass rows, parapet band. Render2 viewed.

Gaps/held: Canopy from text dims (not footprint); SIGNAL as orange blocks; tower height estimated. Publishable, not held.

Script: pipeline/manual/03001186.py; renders render1 / render2. Independent review done (iteration 3, below).

Independent review (iteration 3, reviewer did not sculpt): Sources: Cache Text S7 pp1-3 + Photos pp1/3/5/7 viewed; render2 viewed; reviewer did not sculpt.
Fixes: Dark SIGNAL panel + orange letter blocks on tower front facet; dark canopy fascia/slab; glass garage door replacing white panel; closed open flat roof; view N+E front corner.
Render3 viewed: render3. Remaining gaps: SIGNAL as blocks not letterforms; sign panel partly painter-hidden in render3; canopy from text dims; tower height estimated.
Verdict: publishable, not held.
