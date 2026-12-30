---
nrhp_ref: 00000448
nrhp_refs_all:
- 00000448
name: Fairmount Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1920 NW 26th Ave.
gers_id: 295179c5-f571-4b44-96bc-889dd258596e
status: finished
publishable: true
held_reason: null
lon: -122.70436631578947
lat: 45.536465868421054
eave_height_m: 6.3
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000448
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
source_script: pipeline/manual/00000448.py
model_file: models/oregon/multnomah/models-by-gers/295179c5-f571-4b44-96bc-889dd258596e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70436631578947
  lat: 45.536465868421054
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000130000002fd571a117ad5ec0470955c5afc446403d02c98514ad5ec023bda8ddafc4464072b9669714ad5ec00f12fd35b4c44640f27fa20d1bad5ec003acfa01b4c4464034e5f9c21aad5ec0d798219fa1c44640d45ae21211ad5ec054724eeca1c446406831c22511ad5ec099261186a6c446407123c04417ad5ec0e0be6955a6c446404dc00a4b17ad5ec04bf95ae1a7c4464080a1a24511ad5ec003610212a8c44640bc5d2f4d11ad5ec0cd898741aac4464027e60fbc10ad5ec073863d48aac446409e4720b910ad5ec00994032ca8c44640feb1b5630fad5ec06ecf3d35a8c44640e658de550fad5ec09714692cabc44640dee2868414ad5ec0eae4b10babc44640ccbcb09014ad5ec0fa15212baec4464089d8bb9a17ad5ec01e62cd12aec446402fd571a117ad5ec0470955c5afc44640
  bbox:
  - -122.7047762
  - 45.5361823
  - -122.704061
  - 45.5367496
  index_anchor_offset_m: 3.84
---

# 00000448 — Fairmount Hotel

1920 NW 26th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `295179c5-f571-4b44-96bc-889dd258596e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000448.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Courtyard elevations simplified; solarium porch enclosure not modelled (historic, removed)
- Foundation slope to north simplified

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000448 Fairmount Hotel — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/00000448-Text.pdf` / `00000448-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/00000448.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `295179c5-f571-4b44-96bc-889dd258596e`. No generic generator, no photo textures.

View compared: west (main) elevation. Matched: E-plan, porch, quoins, stucco/shingle storeys, flat roof, skylights.

### Iteration 1 -> 2
azimuth to west front; roof cap restored after band-only left void. Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
courtyard elevations simplified. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/295179c5-f571-4b44-96bc-889dd258596e/metadata.json` (iterations=2).

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: render2 azimuth showed courtyards, not west main elevation (photo); flat_roof centroid fan roofed over both courtyards in glTF; skylights oversize. Fixed: AZ 140->300 (west front, porch+portico+quoins), wing-by-wing roof slabs leaving courtyards open, skylights 2.6->2.0m. Render3 viewed vs west-elevation photo. Remaining: courtyard elevations simplified; foundation slope simplified.
Metadata iterations=3, renders render1-3.
