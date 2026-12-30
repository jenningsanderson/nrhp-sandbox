---
nrhp_ref: '85000294'
nrhp_refs_all:
- '85000294'
name: Monastery of the Precious Blood
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1208 SE 76th
gers_id: 159bf39e-8b1d-4c33-a663-b7a8f81ed91b
status: finished
publishable: true
held_reason: null
lon: -122.58475956285713
lat: 45.51410040571428
eave_height_m: 10.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000294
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
source_script: pipeline/manual/85000294.py
model_file: models/oregon/multnomah/models-by-gers/159bf39e-8b1d-4c33-a663-b7a8f81ed91b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.58475956285713
  lat: 45.51410040571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000023000000be8b529d69a55ec0ee4e88cad0c14640a04495ab69a55ec0f8fe06edd5c14640ffd368cd6aa55ec0510251e6d5c14640f3b281cf6aa55ec045decdaed6c14640fe5a03006ca55ec09ee117a8d6c146400a7ceafd6ba55ec02783a3e4d5c1464063658fab6ca55ec03fc571e0d5c146404b23c1af6ca55ec04ac91759d7c146408cad56dc6ea55ec0274f594dd7c1464050f1c9d46ea55ec058699c97d4c14640d9c067356ea55ec0ab67f79ad4c14640b041ba336ea55ec058b15307d4c1464063ec29de6da55ec082300109d4c1464027309dd66da55ec0ad174339d1c146404a73751170a55ec0899d842dd1c146401ad8cf0770a55ec09124ad9dcdc14640e06932e36da55ec0b59e6ba9cdc14640458e63da6da55ec0cebe9767cac14640d9a6c2e96ea55ec0bc81b861cac146409eea35e26ea55ec08832af7ec7c14640566c825e6ea55ec047713381c7c14640982dfe5b6ea55ec071ae6186c6c14640d38acae16ea55ec0b26fdd83c6c14640622ea9da6ea55ec00d37e0f3c3c146409f94490d6da55ec072721afdc3c14640c20e08196da55ec08e4b0b4dc8c1464063f261516ca55ec076093d51c8c146408d710f536ca55ec010864bd8c8c14640528770276ca55ec0a54522d9c8c146402808c3256ca55ec0cfde7426c8c14640d086b2a668a55ec02e15c039c8c146405925a2a968a55ec09fca694fc9c14640189238d068a55ec00a0b934ec9c1464035d6598869a55ec0b70c384bc9c14640be8b529d69a55ec0ee4e88cad0c14640
  bbox:
  - -122.5849651
  - 45.5137925
  - -122.5845124
  - 45.5143844
  index_anchor_offset_m: 4.8
---

# 85000294 — Monastery of the Precious Blood

1208 SE 76th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `159bf39e-8b1d-4c33-a663-b7a8f81ed91b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000294.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000294 — Monastery of the Precious Blood, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/85000294-Text.pdf` + Photos `conflation/oregon/cache/85000294-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Spanish Colonial Revival 1923 E-plan central chapel projecting west, stucco, low hip red tin tile exposed rafter ends, cupola gilded cross, symmetrical sash, huge arched chapel window + arcades in photo

Model: bespoke script `pipeline/manual/85000294.py`, rooted in Overture footprint 1324 m2, GERS `159bf39e-8b1d-4c33-a663-b7a8f81ed91b`, front outward azimuth 269 deg, eave 10.2 m, total 13.0 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/159bf39e-8b1d-4c33-a663-b7a8f81ed91b/` (metadata.json + model.gltf only, 978073 bytes, sha256 f7b76deb11ac0beb…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/85000294-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: duplicated chapel arch panel + pediment layered over projecting west chapel, cupola tiny; removed duplicate panel/pediment, enlarged cupola/cross, single tall arched chapel window. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/159bf39e-8b1d-4c33-a663-b7a8f81ed91b/` metadata.json + model.gltf only (977774 bytes, sha256 a47594b25ac2…). No manifest/sculpt-progress updated, no publishing.
