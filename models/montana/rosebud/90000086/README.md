---
nrhp_ref: '90000086'
nrhp_refs_all:
- '90000086'
name: Brotherhood of Locomotive Engineers Hall
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: 262 S. 7th Ave.
gers_id: 909c8459-6bd5-4fc0-946d-219fcaf029b4
status: finished
publishable: true
held_reason: null
lon: -106.67981662
lat: 46.26204836
eave_height_m: 3.1
total_height_m: 6.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000086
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
source_script: pipeline/manual/90000086.py
model_file: models/montana/rosebud/models-by-gers/909c8459-6bd5-4fc0-946d-219fcaf029b4.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.67981662
  lat: 46.26204836
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 0103000000010000000500000065c2d43b81ab5ac012013dc38a214740cfd14fdd81ab5ac0fa8a24308c214740e008f76f83ab5ac0efb490db8a2147404059e7ce82ab5ac0072ba96e8921474065c2d43b81ab5ac012013dc38a214740
  bbox:
  - -106.6798973
  - 46.2620066
  - -106.6797628
  - 46.2620907
  index_anchor_offset_m: 1.03
---

# 90000086 — Brotherhood of Locomotive Engineers Hall

262 S. 7th Ave., Forsyth, Rosebud County, Montana.

Status **finished**. GERS `909c8459-6bd5-4fc0-946d-219fcaf029b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000086.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive footprint (see evidence); if field/OSM shows hall merged into 5295fa09, rematch needed
- Colours white stucco per text, B/W photo

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000086 Brotherhood of Locomotive Engineers Hall — REVIEW (Rosebud/Chouteau churn 2026-12-28)**

Match: matched GERS 909c8459-6bd5-4fc0-946d-219fcaf029b4 assumptive=True tier B distanceM 87.6 areaM2 49.3
Evidence: Nearest cb708d59/b2dee74d (15-16m, S 6th Ave houses 250/242) rejected: NRHP point is a block west of listed 262 S 7th Ave; west-side-of-7th text + address sequence 209/241/245/262/280/350 S 7th places hall NW of 280 house; 5295fa09 (197.6m2, contains 280 South 7TH Avenue) rejected as hall: house-scale merged plan, not small single-level rectangular hall; Reassigned 909c8459 (49.3m2, 8.6x5.6m rectangle, 87.6m from NRHP pt) immediately NW of 280 house along 7th Ave = 262 address position, small end-gable scale; marker at S7th/Front postal 278 corroborates vicinity. ASSUMPTIVE: could be ancillary building; no name/address point inside

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000086.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000086.pdf (cache conflation/rosebud-chouteau-churn/cache/90000086-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 initial bespoke sculpt rooted in latest-Overture footprint, compared vs nomination photos
- render2 judge fixes: Ingomar steeper hips/taller tower; Engine smaller bell tower/door+dormer reposition; Grand Union denser windows; Lonetree SE gable windows; BLE/Pumping unchanged (passed)
- render3 same-agent critical judge re-render, no further change

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 3} mean 3.6. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive footprint (see evidence); if field/OSM shows hall merged into 5295fa09, rematch needed
- Colours white stucco per text, B/W photo

Result: finished models/montana/rosebud/models-by-gers/909c8459-6bd5-4fc0-946d-219fcaf029b4.gltf bytes=33892 sha256=681193a28689968b507f0f39656010a3562bcef9b77b2542a8951c4a12b97b68
