---
nrhp_ref: '79002080'
nrhp_refs_all:
- '79002080'
name: Point Comfort Lodge
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 27505 Rocky Point Rd.
gers_id: ada6190a-0185-4d3b-90b2-d80e25547917
status: finished
publishable: true
held_reason: null
lon: -122.0900939
lat: 42.47177190000001
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002080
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
source_script: pipeline/manual/79002080.py
model_file: models/oregon/klamath/models-by-gers/ada6190a-0185-4d3b-90b2-d80e25547917.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -122.0900939
  lat: 42.47177190000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000002baf4b43c3855ec0c838903f623c45406712503cc2855ec0fe65f7e4613c4540d943fb58c1855ec012d89c83673c4540a23bd22ac4855ec02a5cea7b683c454030ae02c6c4855ec05b069ca5643c454036c75e94c5855ec0c6a2e9ec643c4540301e94e6c5855ec0e565a8e5623c45405ae5f857c5855ec0983e2ab4623c4540d6be25a5c5855ec03ab2f2cb603c4540cba3761ac4855ec00a760d44603c4540ef062c14c4855ec03423cd69603c4540c6e63e94c3855ec0f8382e3e603c45402baf4b43c3855ec0c838903f623c4540
  bbox:
  - -122.0902039
  - 42.4716871
  - -122.089926
  - 42.4719386
  index_anchor_offset_m: 2.82
---

# 79002080 — Point Comfort Lodge

27505 Rocky Point Rd., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `ada6190a-0185-4d3b-90b2-d80e25547917`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002080.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002080 — Point Comfort Lodge (Klamath Falls)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/79002080-Text.pdf`, `79002080-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1911 lodge 2st cedar shingle rectangular 90ft facade, H-shaped shingled roof lateral+transverse gables, ribbon casements, central masonry chimney, garden room east; photo low shingle lodge gables

Model: bespoke `pipeline/manual/79002080.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 390 m2, GERS `ada6190a-0185-4d3b-90b2-d80e25547917`).
Eave 5.6 m, total 8.4 m, roof `gable`, floors/opening rows 2.
Features written in script: chim, porch.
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

Files: script `pipeline/manual/79002080.py`; packet `models/oregon/by-gers/ada6190a-0185-4d3b-90b2-d80e25547917/model.gltf` +
`metadata.json` (152005 bytes, sha256 befc26652aec…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002080-Text.pdf`), nomination photos viewed (`79002080-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: invented front porch contradicts Sec7 (terrace removed, only entry canopy; garden room on lakeside); porch removed, azimuth to west principal facade, ribbon-window spacing tightened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
