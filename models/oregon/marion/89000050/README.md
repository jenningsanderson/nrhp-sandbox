---
nrhp_ref: '89000050'
nrhp_refs_all:
- '89000050'
name: St. Pierre, Edward W., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 2425 Eola Dr.
gers_id: 53722a71-0868-4bd5-9e09-52b6964c4c2a
status: finished
publishable: true
held_reason: null
lon: -123.08192435555556
lat: 44.94457445555555
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000050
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
source_script: pipeline/manual/89000050.py
model_file: models/oregon/marion/models-by-gers/53722a71-0868-4bd5-9e09-52b6964c4c2a.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.08192435555556
  lat: 44.94457445555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000330bfec83ec55ec08ae3c0abe578464070b6b9313dc55ec00e38a682e5784640cf90e0fc3cc55ec0a6327b8fe9784640aba0585d3dc55ec0a02d8c99e978464087269a513dc55ec02ffce07cea7846405d59fd6c3fc55ec08e603eb4ea784640c8de41a23fc55ec0fb6a589de6784640a45016be3ec55ec0b476db85e6784640330bfec83ec55ec08ae3c0abe5784640
  bbox:
  - -123.0820089
  - 44.9445041
  - -123.0818474
  - 44.9446626
  index_anchor_offset_m: 0.96
---

# 89000050 — St. Pierre, Edward W., House

2425 Eola Dr., Salem, Marion County, Oregon.

Status **finished**. GERS `53722a71-0868-4bd5-9e09-52b6964c4c2a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000050.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000050 — St. Pierre, Edward W., House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/89000050-Text.pdf, 89000050-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st Craftsman 35x50ft intersecting gable, east major elevation, hip porch east, porches W/S, multipane windows, exposed purlins; photo Craftsman house porch gable

Model: bespoke `pipeline/manual/89000050.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 183 m2, GERS `53722a71-0868-4bd5-9e09-52b6964c4c2a`).
Eave 6.2 m, total 8.8 m, roof `gable`, floors/opening rows 2,
front azimuth ~94deg. Features written in script: porch, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000050.py`; packet `models/oregon/by-gers/53722a71-0868-4bd5-9e09-52b6964c4c2a/model.gltf` +
`metadata.json` (90919 bytes, sha256 27b160049354…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000050-Text.pdf`), nomination photos viewed (`89000050-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: intersecting front gable and hip east porch were generic; front cross-gable, hip porch posts and exposed purlin eave band added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
