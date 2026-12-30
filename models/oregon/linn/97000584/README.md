---
nrhp_ref: '97000584'
nrhp_refs_all:
- '97000584'
name: Lebanon Southern Pacific Railroad Depot
state: oregon
county: Linn
county_slug: linn
city: Lebanon
address: 735 Third St.
gers_id: 0cffc622-f781-4bce-b244-2b718095332c
status: finished
publishable: true
held_reason: null
lon: -122.9101508
lat: 44.5388716
eave_height_m: 3.9
total_height_m: 7.199999999999999
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000584
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000584.py
model_file: models/oregon/linn/models-by-gers/0cffc622-f781-4bce-b244-2b718095332c.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.9101508
  lat: 44.5388716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000809f71e140ba5ec0dd43c2f7fe444640266e15c440ba5ec04fce50dcf144464045d5af743eba5ec0efc517edf14446409e060c923eba5ec0adbf2500ff444640809f71e140ba5ec0dd43c2f7fe444640
  bbox:
  - -122.91021
  - 44.538631
  - -122.910062
  - 44.539032
  index_anchor_offset_m: 4.53
---

# 97000584 — Lebanon Southern Pacific Railroad Depot

735 Third St., Lebanon, Linn County, Oregon.

Status **finished**. GERS `0cffc622-f781-4bce-b244-2b718095332c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000584.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 11.7x44.3m is wider/longer than 7.6x41.1m walls in text: treated as eaves/platform extent, walls inset to text dims, roof spans footprint; exact bay/freight-door spacing from text counts + photos, not measured
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000584 Lebanon Southern Pacific Railroad Depot — REVIEW**

Status: **publishable**

Evidence: Nomination Text Sec.7 read and Photos viewed from cache
(`conflation/oregon/cache/97000584-Text/Photos.pdf`): 1908 SP Plan 23
combination depot, 25x135 ft, one-story wood frame, Colonial yellow drop
siding, light-brown trim, dark reddish east skirt, standing-seam metal gable
roof with north/south pent roofs, wide bracketed eaves, five-window west
(track) bay, seven freight doors (3E/1S/3W), three pedestrian doors, tall
6/6 windows, short brick chimney, timber loading platform/ramp.

Iteration (render1 -> render2, vs photos): Render1 (east view) had
painter-sort roof artifacts from single 41 m wall/roof quads and box top caps,
oversized floating eave brackets, and hid the track-side bay. Segmented
walls/frieze/roof into open quads, shrank brackets, darkened freight doors,
and re-rendered from the west/south (track side, as in west-elevation photo).
Render2 reads as the long low pent-roofed depot with bay and freight doors.

Gaps/held: Footprint 11.7x44.3 m is wider/longer than the 7.6x41.1 m walls
in the text; treated as eaves/platform extent — walls inset to text dims,
roof spans the footprint. Bay/door spacing from text counts + photos, not
measured. Not held.

Script: `pipeline/manual/97000584.py` · Renders: render1, render2

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read + Photos pages rendered/viewed + render2 viewed. Largest: render2 main eave was as wide as the pent roofs, so pents read as detached wings (photos #3 north/#5 south show pent wider than main eave, gable triangle above pent); roof grey vs moss-green SP scheme (SHPO comments); platform ran past middle west freight door toward bay vs Text Sec.7 current platform ending at that door. Fixed all three; render3 viewed vs west/south photos. Remaining: footprint-vs-wall inset inference, door spacing unmeasured.
Metadata iterations=3, renders render1-3.
