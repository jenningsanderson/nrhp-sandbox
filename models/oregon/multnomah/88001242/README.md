---
nrhp_ref: '88001242'
nrhp_refs_all:
- '88001242'
name: Price, O. L., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2681 SW Buena Vista
gers_id: c9294576-6c9e-4279-8725-0a6ad3793065
status: finished
publishable: true
held_reason: null
lon: -122.704308595
lat: 45.509431095000004
eave_height_m: 8.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001242
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/88001242.py
model_file: models/oregon/multnomah/models-by-gers/c9294576-6c9e-4279-8725-0a6ad3793065.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.704308595
  lat: 45.509431095000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000014000000859dbd8e13ad5ec055b5ee3037c14640ba545ba013ad5ec07ea42d5338c14640421b255415ad5ec09057d6ec37c1464037e3344415ad5ec0ea74c53137c146408466d7bd15ad5ec06df7bc2c37c146405aa20e8615ad5ec09a6038d730c146403dee5bad13ad5ec07c759f2d31c14640fc2ce0af13ad5ec00ababda431c14640d33da18d12ad5ec046d26ef431c146403862d28412ad5ec0e07c8f9f32c146404a5a965412ad5ec03fb3dab232c146405003610212ad5ec057adf13e33c14640e5ab2ef111ad5ec062b197b734c1464092f2ee2312ad5ec0c776082d35c1464062b36d6212ad5ec0568d148035c14640fc016ac512ad5ec050e449d235c14640f61384e112ad5ec097be219e36c14640f66fa82913ad5ec0cc199b6736c14640a98d452e13ad5ec07e62ae5637c14640859dbd8e13ad5ec055b5ee3037c14640
  bbox:
  - -122.704452
  - 45.509303
  - -122.7042201
  - 45.5095314
  index_anchor_offset_m: 4.07
---

# 88001242 — Price, O. L., House

2681 SW Buena Vista, Portland, Multnomah County, Oregon.

Status **finished**. GERS `c9294576-6c9e-4279-8725-0a6ad3793065`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001242.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001242 — Price, O. L., House, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/88001242-Text.pdf` + Photos `conflation/oregon/cache/88001242-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Mediterranean Revival 1928-29 2.5st stucco irregular plan red tile hip roofs, formal west facade central bay leaded casements iron balcony scrolls, south arched portico tile gable, septagonal bay east, stucco chimney terra-cotta flues

Model: bespoke script `pipeline/manual/88001242.py`, rooted in Overture footprint 333 m2, GERS `c9294576-6c9e-4279-8725-0a6ad3793065`, front outward azimuth 267 deg, eave 8.4 m, total 11.6 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/c9294576-6c9e-4279-8725-0a6ad3793065/` (metadata.json + model.gltf only, 326127 bytes, sha256 0197f13151271ae2…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/88001242-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: septagonal bay + arch-all openings obscured west formal facade central bay/iron balcony + south arched portico; added central balcony rail, arched portico panel, tile eave band kept. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/c9294576-6c9e-4279-8725-0a6ad3793065/` metadata.json + model.gltf only (336497 bytes, sha256 4e812ba2cd59…). No manifest/sculpt-progress updated, no publishing.
