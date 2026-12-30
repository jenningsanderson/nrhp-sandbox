---
nrhp_ref: '76001580'
nrhp_refs_all:
- '76001580'
name: Vonder Ahe, Fred, House and Summer Kitchen
state: oregon
county: Clackamas
county_slug: clackamas
city: Molalla
address: 625 Metzler Ave.
gers_id: 8de66d9c-c656-4325-8351-ee6bc04e258e
status: finished
publishable: true
held_reason: null
lon: -122.58036427142858
lat: 45.142742157142855
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001580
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
source_script: pipeline/manual/76001580.py
model_file: models/oregon/clackamas/models-by-gers/8de66d9c-c656-4325-8351-ee6bc04e258e.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.58036427142858
  lat: 45.142742157142855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 010300000001000000070000005f8a613d24a55ec059839c9c46924640344a97fe25a55ec0a6be87a6479246400a24720b27a55ec0d7c45d1844924640c4245cc823a55ec067fb462a429246403068210123a55ec0d7aab8cc44924640a0a7018324a55ec0fa38e4b0459246405f8a613d24a55ec059839c9c46924640
  bbox:
  - -122.5805081
  - 45.1426442
  - -122.5802615
  - 45.1428116
  index_anchor_offset_m: 2.64
---

# 76001580 — Vonder Ahe, Fred, House and Summer Kitchen

625 Metzler Ave., Molalla, Clackamas County, Oregon.

Status **finished**. GERS `8de66d9c-c656-4325-8351-ee6bc04e258e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001580.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001580 — Vonder Ahe, Fred, House and Summer Kitchen, Molalla**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/76001580-Text.pdf` + Photos `conflation/oregon/cache/76001580-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: late Federal farmhouse 1869 full 2st five-bay plank 6/6 sash symmetrical blank middle upper, simple gable boxed cornice mid chimney blank ends, east kitchen ell south porch chamfered posts; summer kitchen separate not in footprint assumed

Model: bespoke script `pipeline/manual/76001580.py`, rooted in Overture footprint 195 m2, GERS `8de66d9c-c656-4325-8351-ee6bc04e258e`, front outward azimuth 203 deg, eave 6.2 m, total 9.4 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/8de66d9c-c656-4325-8351-ee6bc04e258e/` (metadata.json + model.gltf only, 40275 bytes, sha256 511f8b426fa6a4b3…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/76001580-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: five upper windows included blank middle bay (Sec7 eight windows, middle upper blank, asymmetrical door); removed upper panel row, replaced with four upper windows leaving centre blank, offset door panel. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/8de66d9c-c656-4325-8351-ee6bc04e258e/` metadata.json + model.gltf only (39940 bytes, sha256 0de8c9456177…). No manifest/sculpt-progress updated, no publishing.
