---
nrhp_ref: '89000124'
nrhp_refs_all:
- '89000124'
name: Thompson, Clark, House
state: oregon
county: Hood River
county_slug: hood_river
city: Cascade Locks
address: 22 NW Cragmont
gers_id: cb941059-ea51-4e55-9338-e81da6fd77b2
status: finished
publishable: true
held_reason: null
lon: -121.8842676625
lat: 45.67434085625
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000124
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
source_script: pipeline/manual/89000124.py
model_file: models/oregon/hood_river/models-by-gers/cb941059-ea51-4e55-9338-e81da6fd77b2.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.8842676625
  lat: 45.67434085625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001000000011cd977299785ec06688be164fd64640c315ab619a785ec0fc1fbb664dd646405260014c99785ec068f052454cd64640885f56cd98785ec0f0b9b8324dd646408e95f32098785ec08693347f4cd64640e9fd350f96785ec0e3a36a6050d64640ba371a1b95785ec05972704452d64640072eeaee95785ec00b8d710f53d64640303a6a9695785ec029ba89b553d6464042a2bf8696785ec0fe7c5bb054d6464041cd357197785ec0c498f4f752d646409483d90498785ec0298c779153d64640534c947398785ec08eb344c252d64640354af2b798785ec0dcf4673f52d6464071372d1d98785ec0fa83dca051d6464011cd977299785ec06688be164fd64640
  bbox:
  - -121.8844227
  - 45.6742026
  - -121.8841007
  - 45.6744595
  index_anchor_offset_m: 3.62
---

# 89000124 — Thompson, Clark, House

22 NW Cragmont, Cascade Locks, Hood River County, Oregon.

Status **finished**. GERS `cb941059-ea51-4e55-9338-e81da6fd77b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000124.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000124 — Thompson, Clark, House, Cascade Locks**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/89000124-Text.pdf` + Photos `conflation/oregon/cache/89000124-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Shingle/Arts&Crafts Cragmont 1906 2.5st rectangular ground 3458sqft, shiplap lower shingle upper band, side gable front offset gambrel cross gable west hip extension, north porch 39ft brick piers, shed dormers brick chimneys

Model: bespoke script `pipeline/manual/89000124.py`, rooted in Overture footprint 310 m2, GERS `cb941059-ea51-4e55-9338-e81da6fd77b2`, front outward azimuth 307 deg, eave 7.0 m, total 10.8 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/cb941059-ea51-4e55-9338-e81da6fd77b2/` (metadata.json + model.gltf only, 210042 bytes, sha256 f262cda89f366eb4…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/89000124-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: pediment vs offset gambrel cross gable front; removed pediment, added gambrel cross-gable panel + north porch brick piers. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/cb941059-ea51-4e55-9338-e81da6fd77b2/` metadata.json + model.gltf only (212788 bytes, sha256 05060403a49c…). No manifest/sculpt-progress updated, no publishing.
