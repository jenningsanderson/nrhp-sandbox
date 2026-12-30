---
nrhp_ref: '88001038'
nrhp_refs_all:
- '88001038'
name: Arminius Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1022--1038 SW Morrison St.
gers_id: 5ffee844-fddd-4e13-b4af-ea5d5b8654af
status: finished
publishable: true
held_reason: null
lon: -122.68284298333333
lat: 45.520073483333334
eave_height_m: 12.7
total_height_m: 13.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001038.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001038.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001038
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 15.5x31.4m matches 50x100ft lot; north edge split in two, east blank party
    wall respected
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88001038.py
model_file: models/oregon/multnomah/models-by-gers/5ffee844-fddd-4e13-b4af-ea5d5b8654af.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68284298333333
  lat: 45.520073483333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000c9cdcbbcb0ab5ec0cd3b4ed191c24640b6847cd0b3ab5ec06728ee7893c246408bf95ee8b6ab5ec0c053122395c246400d03f115b8ab5ec08c3853d790c246408177f2e9b1ab5ec09a208f858dc24640c9cdcbbcb0ab5ec0cd3b4ed191c24640
  bbox:
  - -122.6831107
  - 45.5199439
  - -122.6826622
  - 45.5201763
  index_anchor_offset_m: 3.7
---

# 88001038 — Arminius Hotel

1022--1038 SW Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `5ffee844-fddd-4e13-b4af-ea5d5b8654af`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001038.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 15.5x31.4m matches 50x100ft lot; north edge split in two, east blank party wall respected

## Gaps

- Render1 fix: AZ to north/west fronts, flat-roof fan replaced with slab (fan read as pitched roof); Greek-key frieze/medallion/lozenge spandrels and lettering not modeled; tripartite grouping approximated by panel rhythm
- Height from 3-story proportions/photos; Overture heightM 14.7 higher than modeled 13.55 incl pediment

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001038 Arminius Hotel (Portland) — manual review**

GERS: 5ffee844-fddd-4e13-b4af-ea5d5b8654af

### Evidence (nomination text read + photos viewed)
- Text: 3-story 50x100ft flat-roof, buff pressed brick, rock-faced ashlar ground story/belt, deep entablature+central pediment, north 5-bay tripartite/Palladian 3rd story, west 3 bays, south 6 plain openings/floor, east blank, west fire escape
- Photos viewed: corner masonry block, stone ground floor, arched top windows, heavy cornice, storefronts

### Gaps / simplifications
- Render1 fix: AZ to north/west fronts, flat-roof fan replaced with slab (fan read as pitched roof); Greek-key frieze/medallion/lozenge spandrels and lettering not modeled; tripartite grouping approximated by panel rhythm
- Height from 3-story proportions/photos; Overture heightM 14.7 higher than modeled 13.55 incl pediment

### Footprint
Footprint 15.5x31.4m matches 50x100ft lot; north edge split in two, east blank party wall respected

### Iteration
Render1 viewed against photos, largest discrepancies fixed, render2 viewed. Renders: render1, render2. Eave 12.7 m, total 13.95 m, 1428 triangles, 211860 bytes. Held: False.

### Independent review (render3, reviewer did not sculpt) — FIXED publishable
Cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed. North tripartite/Palladian density was 6 windows/floor vs text 5 bays (4x3 + paired center); now 7+7 narrow panels/floor, west 6 (1+2+3 bays), central pediment enlarged+antefix, roof slab recentered/shrunk. Footprint 492m2/15.5x31.4m matches 50x100ft, east blank respected — challenged, stands. Iterations: 3. Output: 211860 bytes, 1428 tris, eave 12.7m total 13.95m. Held: False.
