---
nrhp_ref: '79002066'
nrhp_refs_all:
- '79002066'
name: First Baptist Church
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 241 Hargadine St.
gers_id: f0480356-c995-4fdb-bb33-6c5a4b64156a
status: finished
publishable: true
held_reason: null
lon: -122.7128519
lat: 42.1950468
eave_height_m: 8.6
total_height_m: 15.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002066
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 27.6x25.1m rotated, area 388m2 vs text 55x85ft (435m2); apse arc present
    in footprint east edge, towers composed inside
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002066.py
model_file: models/oregon/jackson/models-by-gers/f0480356-c995-4fdb-bb33-6c5a4b64156a.gltf
index: models/oregon/jackson/index.yaml
---

# 79002066 — First Baptist Church

241 Hargadine St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `f0480356-c995-4fdb-bb33-6c5a4b64156a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 27.6x25.1m rotated, area 388m2 vs text 55x85ft (435m2); apse arc present in footprint east edge, towers composed inside

## Gaps

- Tower plan positions approximated within footprint corners; apse roof simplified dome for semicircular slope

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002066 First Baptist Church, Ashland — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/79002066-Text.pdf` / `79002066-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/79002066.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `f0480356-c995-4fdb-bb33-6c5a4b64156a`. No generic generator, no photo textures.

View compared: c.1911 + 1979 street elevations. Matched: Mission stucco, corner towers, shaped parapets, stained panels, apse.

### Iteration 1 -> 2
roof ridge lowered, stained panels enlarged; azimuth reverted to street view. Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
tower positions approximated in footprint corners. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/f0480356-c995-4fdb-bb33-6c5a4b64156a/metadata.json` (iterations=2).

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: render2 azimuth showed apse/rear, not street facade; roof ridge high/dark behind parapet; tower caps oversize pyramids; shaped parapets weak. Fixed: AZ 200->300 (street facade, 3 stained panels + arched door, apse right), ridge 10.3->9.7m, caps 5.2->4.4m, parapets taller/wider. Render3 viewed vs c.1911 photo. Remaining: tower positions approximated in footprint corners; apse roof dome for semicircular slope; footprint area 388 vs text 435m2.
Metadata iterations=3, renders render1-3.
