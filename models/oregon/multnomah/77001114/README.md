---
nrhp_ref: '77001114'
nrhp_refs_all:
- '77001114'
name: West Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5000 N. Willamette Blvd.
gers_id: 64f693ca-b899-437e-b395-ec5c381a1a71
status: finished
publishable: true
held_reason: null
lon: -122.72446129722223
lat: 45.57178543888889
eave_height_m: 15.0
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001114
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
source_script: pipeline/manual/77001114.py
model_file: models/oregon/multnomah/models-by-gers/64f693ca-b899-437e-b395-ec5c381a1a71.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.72446129722223
  lat: 45.57178543888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000024000000c96f761060ae5ec016f2adb431c946402198fe8062ae5ec0d6e07d552ec94640bca7172161ae5ec013471e882cc94640ed31ec8b5fae5ec079d047742ac94640c487c89f5eae5ec0317a6ea12bc9464094a707605eae5ec0c60b337e2bc94640d62368275eae5ec0aec964822bc94640caa65ce15dae5ec0f6bde1992bc946400607c5a05dae5ec043e55fcb2bc94640b8df466f5dae5ec0ef703b342cc946405fc5f3635dae5ec06645798b2cc946402f41576c5dae5ec0d10fd9f62cc946400cf5aa845dae5ec054eef4392dc94640953a12795cae5ec0dc6fa3b72ec946405ab2cf085bae5ec064a99ac530c94640f54883db5aae5ec02ff2fcb330c9464084903d8c5aae5ec01db51dae30c94640a27bd6355aae5ec04662ddd330c94640677a2ef859ae5ec02e7c332031c946400228ebdc59ae5ec00a5e995c31c9464037b176ca59ae5ec0e76d11bd31c94640f0ea0bd759ae5ec07bb71e2a32c94640137cd3f459ae5ec0e6536c7132c9464097d0b8cb59ae5ec051f0b9b832c946408ad7ab7e5bae5ec026512ff834c94640489dcab35cae5ec049c5b59036c94640a09740005fae5ec04ba3135333c9464040d422475fae5ec0868db27e33c9464022d2808b5fae5ec0c2493f8633c94640407562c55fae5ec0e090fc7733c946406a392bfd5fae5ec069ead04433c9464034c7a82160ae5ec027cd30ff32c94640045a153c60ae5ec0b1f8f2a732c94640cfb9803c60ae5ec010a5074f32c9464034deb13360ae5ec0520a5f0432c94640c96f761060ae5ec016f2adb431c94640
  bbox:
  - -122.7247622
  - 45.5716081
  - -122.7242304
  - 45.5719777
  index_anchor_offset_m: 5.47
---

# 77001114 — West Hall

5000 N. Willamette Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `64f693ca-b899-437e-b395-ec5c381a1a71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001114.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001114 — West Hall (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/77001114-Text.pdf, 77001114-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 4.5st Richardsonian Romanesque brick, stone ground floor, truncated hip, hipped dormers, pedimented entrance recessed arch, cylindrical towers conical caps flanking front + rear; first photo aerial, form from text

Model: bespoke `pipeline/manual/77001114.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 812 m2, GERS `64f693ca-b899-437e-b395-ec5c381a1a71`).
Eave 15.0 m, total 19.5 m, roof `hip`, floors/opening rows 5,
front azimuth ~316deg. Features written in script: towers2, pediment, archfront, dormers:3, stonebase.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/77001114.py`; packet `models/oregon/by-gers/64f693ca-b899-437e-b395-ec5c381a1a71/model.gltf` +
`metadata.json` (637602 bytes, sha256 1de837c3a054…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/77001114-Text.pdf`), nomination photos viewed (`77001114-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: cylindrical front towers with conical caps and pedimented recessed-arch entrance were barely visible; larger round towers, stone ground floor and entrance arch/pediment added per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
