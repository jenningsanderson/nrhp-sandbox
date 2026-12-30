---
nrhp_ref: '82003162'
nrhp_refs_all:
- '82003162'
name: Washoe Theater
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 305 Main St.
gers_id: 1167efa6-6dda-4767-aba4-9734c4da48d3
status: finished
publishable: true
held_reason: null
lon: -112.95310040000001
lat: 46.12784123076923
eave_height_m: 5.83
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003162
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint polygon (37.7m south edge, ~38m deep, NW notch) fits the theater well
    and walls follow it, except the small south-edge jog at u~24m was straightened to a single south facade
    line, and low/tall split at u=13.5m is inferred from photo p.1. Height mismatch: Overture ML 5.83m
    rejected; auditorium parapet 11.4m and blade sign 13.6m by photo proportion.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003162.py
model_file: models/montana/deer_lodge/models-by-gers/1167efa6-6dda-4767-aba4-9734c4da48d3.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95310040000001
  lat: 46.12784123076923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d000000b998558eff3c5cc0fdef2d51621047409a5fcd01023d5cc0f1cbaa19631047405d1036e1033d5cc05ca736dd57104740cb06e3f1fe3c5cc021f1e148561047406c15b314ff3c5cc05d99017855104740c680913cfc3c5cc0bd8dcd8e54104740bb09be69fa3c5cc06a98eb7e5f10474078f17edcfe3c5cc05122d3eb60104740c58b2a68ff3c5cc0eec4f6a45d104740be0a3a6b013d5cc0e27261495e1047406bdecc43013d5cc0d57cf0355f104740d6ae6422003d5cc0e12aaad95e104740b998558eff3c5cc0fdef2d5162104740
  bbox:
  - -112.9533618
  - 46.1275805
  - -112.952784
  - 46.1280243
  index_anchor_offset_m: 8.04
---

# 82003162 — Washoe Theater

305 Main St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `1167efa6-6dda-4767-aba4-9734c4da48d3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003162.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- main portion or auditorium area is a two-story structure, while the entry and office are one-story
- exterior is finished in striated red brick laid in interesting patterns
- parapet wall above the office and entry courts has a saw tooth line
- two-story section is divided into sections by white panels (three sets)
- central panel section does not extend downward as far as the flanking sets and has a pattern of brick corbelling below it
- three flattened pointed arches that frame the fire exit doors

## Footprint mismatch

Footprint polygon (37.7m south edge, ~38m deep, NW notch) fits the theater well and walls follow it, except the small south-edge jog at u~24m was straightened to a single south facade line, and low/tall split at u=13.5m is inferred from photo p.1. Height mismatch: Overture ML 5.83m rejected; auditorium parapet 11.4m and blade sign 13.6m by photo proportion.

## Gaps

- Interiors (Photos pp.3-17: dome mural, foyer, balcony, stage) not modeled; exterior only
- Blade sign and marquee lettering omitted: blank sign with pale letter blocks
- Marquee modeled as present-day form in photo p.1, not 1936 original
- North/west/east fenestration sparse and partly inferred: only exterior photo is p.1 south/west view
- Church spire at right of photo p.1 is a neighbouring building, not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
