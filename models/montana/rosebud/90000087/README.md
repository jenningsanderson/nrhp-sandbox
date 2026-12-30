---
nrhp_ref: '90000087'
nrhp_refs_all:
- '90000087'
name: Forsyth Water Pumping Station
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: 3rd Ave. at the Yellowstone River
gers_id: 0ffb28fa-debe-4d13-b94c-4a5a8202473a
status: finished
publishable: true
held_reason: null
lon: -106.69013737999998
lat: 46.26638208
eave_height_m: 4.4
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000087
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000087.py
model_file: models/montana/rosebud/models-by-gers/0ffb28fa-debe-4d13-b94c-4a5a8202473a.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.69013737999998
  lat: 46.26638208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000babc395c2bac5ac0fa7c94111722474044334fae29ac5ac05f84848318224740736c98fc2aac5ac07b91bf6a1b224740e9f582aa2cac5ac0168acff819224740babc395c2bac5ac0fa7c941117224740
  bbox:
  - -106.6902262
  - 46.266329
  - -106.690044
  - 46.2664617
  index_anchor_offset_m: 1.44
---

# 90000087 — Forsyth Water Pumping Station

3rd Ave. at the Yellowstone River, Forsyth, Rosebud County, Montana.

Status **finished**. GERS `0ffb28fa-debe-4d13-b94c-4a5a8202473a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Windows largely blocked in 1989 photo; modeled as 2/2 per text remnants
- Roof slight slope approximated

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000087 Forsyth Water Pumping Station — REVIEW (Rosebud/Chouteau churn 2026-12-28)**

Match: matched GERS 0ffb28fa-debe-4d13-b94c-4a5a8202473a assumptive=True tier B distanceM 13.3 areaM2 108.1
Evidence: Nearest 0ffb28fa (13.3m, 108.1m2 OSM rectangle) accepted: N end of N 3rd Ave at Yellowstone River/dike, S facade vehicular entry orientation matches text; 7c158b77 (18.2m, 57.4m2 W) rejected: bridge-side smaller structure, not main rectangular brick station; f3468a87 (34.6m, contains 547 North 3RD Avenue) rejected: addressed house E

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000087.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000087.pdf (cache conflation/rosebud-chouteau-churn/cache/90000087-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 initial bespoke sculpt rooted in latest-Overture footprint, compared vs nomination photos
- render2 judge fixes: Ingomar steeper hips/taller tower; Engine smaller bell tower/door+dormer reposition; Grand Union denser windows; Lonetree SE gable windows; BLE/Pumping unchanged (passed)
- render3 same-agent critical judge re-render, no further change

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 4} mean 3.7. Footprint-fit >=2.5 required to publish.

### Gaps
- Windows largely blocked in 1989 photo; modeled as 2/2 per text remnants
- Roof slight slope approximated

Result: finished models/montana/rosebud/models-by-gers/0ffb28fa-debe-4d13-b94c-4a5a8202473a.gltf bytes=37639 sha256=2142ef495cf50e3f3b5f3f06d03de091f01a4cc81a16e1d7015592b41cebca27
