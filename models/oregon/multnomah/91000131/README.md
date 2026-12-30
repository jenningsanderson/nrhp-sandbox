---
nrhp_ref: '91000131'
nrhp_refs_all:
- '91000131'
name: Pipes, George, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2526 St. Helen's Ct.
gers_id: 7f9c2991-e473-44f1-81f8-2314b2f46bdd
status: finished
publishable: true
held_reason: null
lon: -122.70165554444445
lat: 45.50976313333334
eave_height_m: 4.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000131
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
source_script: pipeline/manual/91000131.py
model_file: models/oregon/multnomah/models-by-gers/7f9c2991-e473-44f1-81f8-2314b2f46bdd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70165554444445
  lat: 45.50976313333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000007301b53e6ac5ec0162301593ec146402b93d04ce6ac5ec09d28aecf41c14640a74c20dbe8ac5ec09d28aecf41c14640a74c20dbe8ac5ec0264003a040c1464053db977de8ac5ec0a9c2fa9a40c14640b3fad97ee8ac5ec08c39beac3fc14640f42e83d6e8ac5ec009b7c6b13fc146405f6facd5e8ac5ec0162301593ec1464007301b53e6ac5ec0162301593ec14640
  bbox:
  - -122.7017124
  - 45.5097152
  - -122.7015564
  - 45.5098209
  index_anchor_offset_m: 2.6
---

# 91000131 — Pipes, George, House

2526 St. Helen's Ct., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7f9c2991-e473-44f1-81f8-2314b2f46bdd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000131.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000131 — Pipes, George, House, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/91000131-Text.pdf` + Photos `conflation/oregon/cache/91000131-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: English Cottage 1923 1.5st modified U c36x36ft stucco, sweeping steep bellcast gable dark shingles, two dominant stucco end chimneys brick tops, three shed dormers front two rear, casements; photo steep roof dormers

Model: bespoke script `pipeline/manual/91000131.py`, rooted in Overture footprint 137 m2, GERS `7f9c2991-e473-44f1-81f8-2314b2f46bdd`, front outward azimuth 270 deg, eave 4.6 m, total 9.4 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/7f9c2991-e473-44f1-81f8-2314b2f46bdd/` (metadata.json + model.gltf only, 110388 bytes, sha256 5c7a45aad31a4f30…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/91000131-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: dormers duplicated (3+3) vs three shed dormers front; removed duplicate call, added dominant stucco end chimneys. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/7f9c2991-e473-44f1-81f8-2314b2f46bdd/` metadata.json + model.gltf only (113864 bytes, sha256 ffd75872a57f…). No manifest/sculpt-progress updated, no publishing.
