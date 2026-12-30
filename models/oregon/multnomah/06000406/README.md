---
nrhp_ref: '06000406'
nrhp_refs_all:
- '06000406'
name: Mallory Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 729 SW 15th Ave.
gers_id: 261a7531-dfab-4214-88bd-ff19f7d685be
status: finished
publishable: true
held_reason: null
lon: -122.68771538000001
lat: 45.521056045
eave_height_m: 29.0
total_height_m: 30.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000406
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: **PUBLISHABLE** (held=false) | Verdict: **PUBLISHABLE** (held=false)
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/06000406.py
model_file: models/oregon/multnomah/models-by-gers/261a7531-dfab-4214-88bd-ff19f7d685be.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68771538000001
  lat: 45.521056045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000014000000055bdbca01ac5ec021698187b3c2464040457af601ac5ec0ecf99ae5b2c246407b8505f703ac5ec04b7265f5b3c24640e07b24ca03ac5ec0689f7d9bb4c24640f2118cde04ac5ec026964a2eb5c246405017299405ac5ec06ee6eb8db5c24640d30c4ee905ac5ec03fc4ab51b4c24640ebc4e57805ac5ec0f7a11c16b4c24640c1148a1906ac5ec0c30a5cc3b1c24640a95cf28906ac5ec00a2debfeb1c24640d3aaf12d07ac5ec0889cbe9eafc246406e2a9cee06ac5ec047ad307dafc24640732cefaa07ac5ec0900942c3acc2464029be90c401ac5ec080d8d2a3a9c2464006d4409800ac5ec000edfdfcadc2464089cf9d60ffab5ec0282cf180b2c246401ebd8685ffab5ec087623c94b2c246400cf3d4d9ffab5ec0570cb2c0b2c246404dcb59e9ffab5ec063e87d88b2c24640055bdbca01ac5ec021698187b3c24640
  bbox:
  - -122.687968
  - 45.520802
  - -122.687462
  - 45.5211656
  index_anchor_offset_m: 8.14
---

# 06000406 — Mallory Hotel

729 SW 15th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `261a7531-dfab-4214-88bd-ff19f7d685be`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000406.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- A:B:B center-bay rhythm and balcony details simplified to paired windows + balconies; rooftop sign lettering not modelled (bulkhead only); lightwell windows from footprint edges
- Render1: centroid-fan roof threw dark triangles across H lightwell, base too grey, windows sparse vs paired photo rhythm; render2 H-leg roof slabs, tan rusticated base, denser paired windows, SE azimuth for east entrance
- Independent review: Windows read wider/squarer than paired 1/1 in photos; A:B:B/balconies simplified; MALLORY sign lettering omitted; small far-window slivers remain in painter render only.

## Judge / review summary

Review verdicts: Verdict: **PUBLISHABLE** (held=false) | Verdict: **PUBLISHABLE** (held=false) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06000406 Mallory Hotel, Portland — manual model review**

Verdict: **PUBLISHABLE** (held=false)

### Evidence
Nomination Text (31pp, S7 read) + Photos (54pp, first 18 viewed + corner full page). 1912 8-story Neo-Classical Revival, H atop full-parcel base (footprint is H), tan brick, paired 1/1 windows, beltcourse, 8th stucco band, bracketed cornice, ground tripartite, east marquee entrance + fire-escape balconies, south secondary entrance/blade sign. Queue 929m2, 30.1m/8fl.

### Iterations (render1 -> render2, both viewed)
R1 fan roof triangles across lightwell, grey base, sparse windows. Fixed ear-clipped H roof cap, tan rusticated base, denser paired windows, SE azimuth. R2 viewed: 8-story tan H block, cornice/bands, marquee; painter render shows far windows through roof (render artifact, geometry capped).

Renders: render1, render2. Script: `pipeline/manual/06000406.py` (bespoke, Overture footprint-rooted via B class, no generic generator, no photo textures).

### Gaps
A:B:B rhythm/balconies simplified; MALLORY sign lettering omitted (bulkhead only).

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **PUBLISHABLE** (held=false)

Evidence: Cache Text S7 read (8-story, H atop full-parcel base, east 3-bay A:B:B, marquee, beltcourse/cornice) + Photos viewed (east, corner, south H legs).

Largest fix (render2 -> render3, render3 viewed): Roof cap rebuilt as subdivided ear-clip of exact H footprint (render2 open tray/far windows through roof); rooftop bulkhead segmented. Render3 solid cap, H notch retained at edges.

Remaining gaps: Windows read wider/squarer than paired 1/1 in photos; A:B:B/balconies simplified; MALLORY sign lettering omitted; small far-window slivers remain in painter render only.
