---
nrhp_ref: '90000844'
nrhp_refs_all:
- '90000844'
name: Multnomah County Poor Farm
state: oregon
county: Multnomah
county_slug: multnomah
city: Troutdale
address: 2126 SW. Halsey St.
gers_id: eff91202-6c68-4af5-8369-5a29cfb4f8ff
status: finished
publishable: true
held_reason: null
lon: -122.40673211272727
lat: 45.53701102181818
eave_height_m: 9.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000844
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000844.py
model_file: models/oregon/multnomah/models-by-gers/eff91202-6c68-4af5-8369-5a29cfb4f8ff.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.40673211272727
  lat: 45.53701102181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000003700000082b34a9f0c9a5ec0dba09ba2c8c446409900b2c60f9a5ec0b754efbac8c446408df6d3da0f9a5ec007d6ccb5c3c44640e6df7888109a5ec08453d5bac3c4464039f5dc9d109a5ec0c23baf67bec44640e00b38f00f9a5ec045bea662bec446408708eef60f9a5ec05ed89aadbcc44640cfe8fd350f9a5ec04c9bbba7bcc446409f64613e0f9a5ec07768588cbac4464064ae0caa0d9a5ec0be2ec37fbac446409432a9a10d9a5ec0ed647094bcc44640ac8e1ce90c9a5ec0db27918ebcc44640a67224e10c9a5ec09fef0280bec446409be447fc0a9a5ec0bc36c071bec44640778192020b9a5ec0287d21e4bcc44640a159c8120c9a5ec0f9f884ecbcc4464018d2e1210c9a5ec07297b32db9c4464000d8ca950b9a5ec089d98129b9c446404dd136a30b9a5ec0f6c9f6c6b5c446408449f1f1099a5ec03e9061bab5c4464036678ef6099a5ec0dfe98486b4c44640f78370bb069a5ec06e765a6db4c446407a0668b6069a5ec0d95427b1b5c4464022574513039a5ec014e3a194b5c446403a99130f039a5ec04f0fc0bcb6c44640dc7f0981019a5ec097d52ab0b6c4464059fd1186019a5ec0382f4e7cb5c44640c273a554f8995ec038d32934b5c44640571c7343f8995ec006b3ae76b9c4464059fd1186019a5ec09bcea9bfb9c446400b1baf8a019a5ec0e3248392b8c44640fedc8607039a5ec0079f419eb8c446404cbfe902039a5ec02a8991cab9c4464050b5ccd8069a5ec0187ac4e8b9c446405cd6b3d6069a5ec0f4b74e6dbac4464050841e7b079a5ec071355772bac44640ea48e471079a5ec0bd0ee6c0bcc44640c6f99b50089a5ec0640b9cc7bcc44640b4bcbc4a089a5ec004cf1841bec44640c7bab88d069a5ec0b7d5ac33bec446406eb76e94069a5ec082f63471bcc4464080f7e9d3059a5ec070b9556bbcc446401bd3b8dc059a5ec018d6e830bac44640ec3d4b46049a5ec05f9c5324bac4464051627c3d049a5ec034fdc863bcc44640b7a05280039a5ec023c0e95dbcc4464034075273039a5ec027e77a91bfc446409f7829d0029a5ec0aa69728cbfc44640f35f7bc1029a5ec0b44d3b46c3c4464087eea364039a5ec031cb434bc3c4464093f88150039a5ec02e43d25dc8c44640a92ee065069a5ec00bf72576c8c446404a26a776069a5ec09015fc36c4c4464023ab11b00c9a5ec0487da367c4c4464082b34a9f0c9a5ec0dba09ba2c8c44640
  bbox:
  - -122.4072642
  - 45.5367562
  - -122.4057778
  - 45.5373758
  index_anchor_offset_m: 12.68
---

# 90000844 — Multnomah County Poor Farm

2126 SW. Halsey St., Troutdale, Multnomah County, Oregon.

Status **finished**. GERS `eff91202-6c68-4af5-8369-5a29cfb4f8ff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000844.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000844 — Multnomah County Poor Farm, Troutdale**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: Georgian main building H plan red brick, hip roof dormers+central belvedere, large stepped/curvilinear central dormer flanked barrel dormers, wide porch, arched window heads; photo main facade (complex: main bldg modelled)
Model: eave 9.0m total 12.5m, rooted in Overture footprint/GERS eff91202-6c68-4af5-8369-5a29cfb4f8ff (3642m2), bespoke script pipeline/manual/90000844.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/90000844.py; models/oregon/by-gers/eff91202-6c68-4af5-8369-5a29cfb4f8ff/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/90000844.py`: central belvedere + stepped central dormer + wide porch (S7 H-plan main bldg).
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
