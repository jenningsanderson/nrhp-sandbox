---
nrhp_ref: '78002293'
nrhp_refs_all:
- '78002293'
name: McManus, Patrick F., House
state: oregon
county: Jackson
county_slug: jackson
city: Phoenix
address: 117 W. 1st St.
gers_id: b6024aa7-026d-4d74-a3ca-d9baf8072f07
status: finished
publishable: true
held_reason: null
lon: -122.8162316
lat: 42.2731023
eave_height_m: 4.0
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002293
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
source_script: pipeline/manual/78002293.py
model_file: models/oregon/jackson/models-by-gers/b6024aa7-026d-4d74-a3ca-d9baf8072f07.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.8162316
  lat: 42.2731023
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c9d00c3d3db45ec07ec27ef4f2224540e8d8e66b3bb45ec0418af0e5f4224540cf90e0fc3cb45ec004f0051cf82245407be871ce3eb45ec0ac68bd29f6224540c9d00c3d3db45ec07ec27ef4f2224540
  bbox:
  - -122.8163334
  - 42.2730394
  - -122.8161268
  - 42.2731967
  index_anchor_offset_m: 1.74
---

# 78002293 — McManus, Patrick F., House

117 W. 1st St., Phoenix, Jackson County, Oregon.

Status **finished**. GERS `b6024aa7-026d-4d74-a3ca-d9baf8072f07`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002293.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002293 — McManus, Patrick F., House (Phoenix)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/78002293-Text.pdf`, `78002293-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1853-55 Classical Revival 1.5st square plan gable rear slope extended over 1st rear addition, full porch 6 square columns shallow hip frieze, cornice returns, brick chimney ridge; photo porch columns gable

Model: bespoke `pipeline/manual/78002293.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 151 m2, GERS `b6024aa7-026d-4d74-a3ca-d9baf8072f07`).
Eave 4.0 m, total 7.0 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, chim.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/78002293.py`; packet `models/oregon/by-gers/b6024aa7-026d-4d74-a3ca-d9baf8072f07/model.gltf` +
`metadata.json` (92043 bytes, sha256 199a94f8acd4…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002293-Text.pdf`), nomination photos viewed (`78002293-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 rear elevation, full porch with 6 square columns invisible; azimuth corrected to front porch elevation, porch deepened, opening rows corrected to 1 main floor + attic. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
