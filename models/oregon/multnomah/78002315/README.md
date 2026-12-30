---
nrhp_ref: '78002315'
nrhp_refs_all:
- '78002315'
name: First Unitarian Church of Portland
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1011 SW 12th Ave.
gers_id: edf14c65-4e5f-4688-99bc-a0b31fcf019a
status: finished
publishable: true
held_reason: null
lon: -122.68563117857143
lat: 45.51844896428572
eave_height_m: 9.6
total_height_m: 31.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002315
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint bbox 33.9x34.8m rotated -21deg area 735m2 incl SW wing; composed inside
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002315.py
model_file: models/oregon/multnomah/models-by-gers/edf14c65-4e5f-4688-99bc-a0b31fcf019a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68563117857143
  lat: 45.51844896428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e000000e1ce8591deab5ec02f803a2f5fc246403ef08c11e4ab5ec0c80a7e1b62c246408599b67fe5ab5ec095ad3fd35cc24640492245aee5ab5ec0d18371265cc24640c16fe8d2e4ab5ec0017ed7b15bc2464049980e42e5ab5ec01fcbcc165ac24640573ecbf3e0ab5ec0506f46cd57c24640fe0f0b10e0ab5ec0dd4bd0155bc246404c9649c3dfab5ec060a0b5ec5ac2464023bb7779dfab5ec054d856fd5bc246400bd869ffdeab5ec09038bfbc5bc2464029acf996deab5ec000789f3e5dc24640db53cd07dfab5ec0dc59057b5dc24640e1ce8591deab5ec02f803a2f5fc24640
  bbox:
  - -122.6858936
  - 45.5183045
  - -122.6854595
  - 45.518619
  index_anchor_offset_m: 3.57
---

# 78002315 — First Unitarian Church of Portland

1011 SW 12th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `edf14c65-4e5f-4688-99bc-a0b31fcf019a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002315.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint bbox 33.9x34.8m rotated -21deg area 735m2 incl SW wing; composed inside

## Gaps

- Steeple height not in text excerpt; proportioned from photo (~31m)
- Pediment lettering/frieze simplified

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002315 First Unitarian Church of Portland — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/78002315-Text.pdf` / `78002315-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/78002315.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `edf14c65-4e5f-4688-99bc-a0b31fcf019a`. No generic generator, no photo textures.

View compared: east+north elevations 1974. Matched: red brick Georgian, columned pediment portico, tiered copper-spire steeple, arched side windows, slate roof.

### Iteration 1 -> 2
azimuth to portico+side, SW wing slab roof. Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
steeple height proportioned from photo. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/edf14c65-4e5f-4688-99bc-a0b31fcf019a/metadata.json` (iterations=2).

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: steeple squat pyramid vs tall needle spire in 1974 photo; cast-stone quoins read as white studs. Fixed: belfry narrowed, spire 4.4m/21.2-30.5 -> 3.5m/20.2-31.0 needle, quoins 0.8->0.55m. Render3 viewed vs east+north photo (portico, tiered steeple, arched side windows). Remaining: steeple height proportioned from photo; pediment lettering simplified.
Metadata iterations=3, renders render1-3.
