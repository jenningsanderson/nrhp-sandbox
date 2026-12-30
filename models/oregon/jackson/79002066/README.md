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
lon: -122.71281961999999
lat: 42.195036264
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
anchor:
  lon: -122.71281961999999
  lat: 42.195036264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000019000000b02b1cf79cad5ec059428875f4184540d965aec29cad5ec0ee8b95e2f4184540925a28999cad5ec09a45836ff518454003a0408e9cad5ec04d327216f61845405dba93999cad5ec07c9c69c2f6184540b0fd09d39cad5ec0a5017278f7184540687cba159dad5ec0b1c398f4f71845405b83adc89ead5ec01527adaef918454061b6aee29ead5ec02708686cf9184540c0bb4b989fad5ec0df27582dfa184540f644d7859fad5ec03354c554fa184540ba6ea532a0ad5ec086387b0cfb18454019181ea0a0ad5ec0bcad9921fa18454060c77f81a0ad5ec00f7ee200fa184540306e5974a1ad5ec057c04efbf7184540a1f88c9fa1ad5ec057ee601ff8184540ada3aa09a2ad5ec0466f021df71845407218cc5fa1ad5ec0db487e69f61845408a439149a1ad5ec09ab51490f6184540c00303089fad5ec0363e93fdf318454020990e9d9ead5ec08fe5b8aef3184540df3653219ead5ec0efedf19df318454092b3b0a79dad5ec0e81615ccf3184540bba8273d9dad5ec0e26d4a1ef4184540b02b1cf79cad5ec059428875f4184540
  bbox:
  - -122.713015
  - 42.1949346
  - -122.7126804
  - 42.1951614
  index_anchor_offset_m: 2.91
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
