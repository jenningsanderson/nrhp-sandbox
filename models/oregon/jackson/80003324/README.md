---
nrhp_ref: '80003324'
nrhp_refs_all:
- '80003324'
name: Furry, Frederic E., House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: SE of Medford at 1720 N. Phoenix Rd.
gers_id: 14e9a333-2378-47cf-86b5-2645b2c922f5
status: finished
publishable: true
held_reason: null
lon: -122.81994947999999
lat: 42.30536348
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003324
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
source_script: pipeline/manual/80003324.py
model_file: models/oregon/jackson/models-by-gers/14e9a333-2378-47cf-86b5-2645b2c922f5.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.81994947999999
  lat: 42.30536348
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000b62110f978b45ec047e6913f18274540fc68ddab7bb45ec03b527de717274540fc68ddab7bb45ec04a6e032d13274540b62110f978b45ec04a6e032d13274540b62110f978b45ec047e6913f18274540
  bbox:
  - -122.8200483
  - 42.3052727
  - -122.8198836
  - 42.3054275
  index_anchor_offset_m: 2.47
---

# 80003324 — Furry, Frederic E., House

SE of Medford at 1720 N. Phoenix Rd., Medford, Jackson County, Oregon.

Status **finished**. GERS `14e9a333-2378-47cf-86b5-2645b2c922f5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003324.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003324 — Furry, Frederic E., House (Medford)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/80003324-Text.pdf`, `80003324-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: farmhouse T-plan 1st 17x24ft block + kitchen ell + 1901-05 2st SE wing, clapboard shingled gables boxed eaves, screened front porch, tripartite window; photo 2st wing + ell

Model: bespoke `pipeline/manual/80003324.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 225 m2, GERS `14e9a333-2378-47cf-86b5-2645b2c922f5`).
Eave 6.0 m, total 8.8 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, bay, chim.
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

Files: script `pipeline/manual/80003324.py`; packet `models/oregon/by-gers/14e9a333-2378-47cf-86b5-2645b2c922f5/model.gltf` +
`metadata.json` (103021 bytes, sha256 71d855814406…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003324-Text.pdf`), nomination photos viewed (`80003324-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 plain long rear mass hid 2-storey SE wing, screened front porch and tripartite window; azimuth corrected to east/south front, porch deepened, invented bay removed (bay replaced by flush tripartite window). Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
