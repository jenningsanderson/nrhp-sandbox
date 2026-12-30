---
nrhp_ref: '80003383'
nrhp_refs_all:
- '80003383'
name: Elgin City Hall and Opera House
state: oregon
county: Union
county_slug: union
city: Elgin
address: Albany and N. 8th Sts.
gers_id: 8bb72f55-f8d2-4d75-838b-80a39b821066
status: finished
publishable: true
held_reason: null
lon: -117.91769359999998
lat: 45.565729899999994
eave_height_m: 9.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003383
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint 553m2 vs 50x100ft main block (465m2) incl rear flies/shed; rear mass retained
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/80003383.py
model_file: models/oregon/union/models-by-gers/8bb72f55-f8d2-4d75-838b-80a39b821066.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -117.91769359999998
  lat: 45.565729899999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000adb200b7b87a5dc0a1eea8d667c84640e95784acb87a5dc0e6fe8fb86cc84640d91b21a8bf7a5dc03f30ecd56cc8464068d608b3bf7a5dc0fa1f05f467c84640adb200b7b87a5dc0a1eea8d667c84640
  bbox:
  - -117.9179504
  - 45.5656689
  - -117.9175216
  - 45.5658214
  index_anchor_offset_m: 3.71
---

# 80003383 — Elgin City Hall and Opera House

Albany and N. 8th Sts., Elgin, Union County, Oregon.

Status **finished**. GERS `8bb72f55-f8d2-4d75-838b-80a39b821066`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003383.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 553m2 vs 50x100ft main block (465m2) incl rear flies/shed; rear mass retained

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003383 — Elgin City Hall and Opera House, Elgin**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/80003383-Text.pdf` + Photos `conflation/oregon/cache/80003383-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: City Hall/Opera 1912 2st brick 50x100ft ashlar ground course, east three tripartite bays central recessed entry Ionic pilasters, entablature corbelled banding dentil cornice broken pediment crest, rear 3st flies + bell tower shed; photos east pediment brick

Model: bespoke script `pipeline/manual/80003383.py`, rooted in Overture footprint 553 m2, GERS `8bb72f55-f8d2-4d75-838b-80a39b821066`, front outward azimuth 91 deg, eave 9.2 m, total 11.4 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint 553m2 vs 50x100ft main block (465m2) incl rear flies/shed; rear mass retained.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/8bb72f55-f8d2-4d75-838b-80a39b821066/` (metadata.json + model.gltf only, 153176 bytes, sha256 7d068fa1c41978b7…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/80003383-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: portico duplicated at two scales + crest; removed smaller first columns/pediment, kept central broken-pediment portico, added entrance steps; rear flies/bell tower labelled gap (footprint depth too shallow to site them without roof slab). Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint 553m2 vs 50x100ft main block (465m2) incl rear flies/shed; rear mass retained.
Packet: `models/oregon/by-gers/8bb72f55-f8d2-4d75-838b-80a39b821066/` metadata.json + model.gltf only (144246 bytes, sha256 c4177e81bf85…). No manifest/sculpt-progress updated, no publishing.
