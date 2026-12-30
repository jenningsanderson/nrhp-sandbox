---
nrhp_ref: 09000060
nrhp_refs_all:
- 09000060
name: Whiteside Theatre
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 361 SW Madison Ave.
gers_id: c394f3f2-5c9b-4c38-8901-acc71dd201de
status: finished
publishable: true
held_reason: null
lon: -123.2621108
lat: 44.56378251428571
eave_height_m: 10.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000060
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
source_script: pipeline/manual/09000060.py
model_file: models/oregon/benton/models-by-gers/c394f3f2-5c9b-4c38-8901-acc71dd201de.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.2621108
  lat: 44.56378251428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000009f573cf5c8d05ec086ccf0fa274846407b0b900dc9d05ec0813dcb9827484640b963fbdac4d05ec0580c0d7a25484640c6e63e94c3d05ec0a37d079a2a48464079d965aec2d05ec0bf709d352e4846403b81fae0c6d05ec07c613255304846409f573cf5c8d05ec086ccf0fa27484640
  bbox:
  - -123.2622713
  - 44.5636437
  - -123.2618824
  - 44.563975
  index_anchor_offset_m: 9.21
---

# 09000060 — Whiteside Theatre

361 SW Madison Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `c394f3f2-5c9b-4c38-8901-acc71dd201de`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000060.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photos not digitized (.bad placeholder) - ornament simplified, heights estimated (auditorium 12.2m, front cornice 10.6m); independent review moved blade centre->SW corner, widened marquee to span front, added box office/central arch frame/fire escape, basket panels buff not teal
- Render1/2 iteration recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**09000060 Whiteside Theatre, Corvallis — PUBLISHABLE**

### Evidence
Substitute text whitesidetheatre.org/history.html (cache absent, NPS not fetched, NOT photo-reviewed): 1922 Italian Renaissance 70x100ft, cream pressed-concrete-brick front, lattice cornice, cartouche/masks, arched art-glass, basket-weave panels, 1950 neon marquee, 6 door pairs, west red-brick exits. Footprint 21.5x~30m matches.

### Iterations (render1 viewed, fixed, render2 viewed)
Render1 AZ showed rear/west, front hidden -> flipped AZ to 340. Render2 cream overlay swallowed window/door panels -> thinned/recessed overlay; front arched windows, doors, marquee+blade now read. Flat-roof fan + rear wall painter artifacts remain in render only.

### Gaps
Heights estimated; ornament simplified; blade sign inferred; photos not viewed.

Script: pipeline/manual/09000060.py; renders render1 / render2. No manifest/progress edits.

### Independent review (render3)
PUBLISHABLE. Nomination Text cache read; Photos cache is .bad PNG placeholder (not digitized, labelled substitute, not photo-reviewed). Fixes: blade sign centre->SW corner projecting perpendicular (bottom at marquee mid-height), marquee widened 13.5m->spans front, rose-tile box office added between 3+3 door pairs, central arch frame over middle 3 arched windows, basket-weave panels teal->buff, west fire-escape landings. Render3 viewed: front/marquee/blade/box office read; flat-roof fan diagonal is render artifact. Footprint 21.5x~30m = 70x100ft, identity strong.
