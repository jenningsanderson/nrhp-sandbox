---
nrhp_ref: '99000641'
nrhp_refs_all:
- '99000641'
name: Kelly, Joseph D. and Margaret, House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 921 E. 7th St.
gers_id: 88371463-f34a-4644-95ed-f66c72014d31
status: finished
publishable: true
held_reason: null
lon: -121.178233
lat: 45.5974354
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000641.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000641.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000641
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
source_script: pipeline/manual/99000641.py
model_file: models/oregon/wasco/models-by-gers/88371463-f34a-4644-95ed-f66c72014d31.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.178233
  lat: 45.5974354
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000dd7c23ba674b5ec046cec29e76cc4640494dbb98664b5ec074b680d07acc464089ee59d7684b5ec0c11f7efe7bcc4640356090f4694b5ec0c3bb5cc477cc4640dd7c23ba674b5ec046cec29e76cc4640
  bbox:
  - -121.178342
  - 45.59737
  - -121.178137
  - 45.597534
  index_anchor_offset_m: 1.86
---

# 99000641 — Kelly, Joseph D. and Margaret, House

921 E. 7th St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `88371463-f34a-4644-95ed-f66c72014d31`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000641.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000641 — Kelly, Joseph D. and Margaret, House (The Dalles)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/99000641-Text.pdf`, `99000641-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1908 Queen Anne/Colonial 2st ~30x40ft truncated hip intersecting gables fishscale gable ends, weatherboard, north porch upper deck columns, kitchen extension south; photo hip/gables porch

Model: bespoke `pipeline/manual/99000641.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 173 m2, GERS `88371463-f34a-4644-95ed-f66c72014d31`).
Eave 6.4 m, total 9.4 m, roof `hip`, floors/opening rows 2.
Features written in script: porch, balcony, bay, gablet.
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

Files: script `pipeline/manual/99000641.py`; packet `models/oregon/by-gers/88371463-f34a-4644-95ed-f66c72014d31/model.gltf` +
`metadata.json` (110685 bytes, sha256 9d52fe929119…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000641-Text.pdf`), nomination photos viewed (`99000641-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating balcony slabs on side elevation hid north porch/upper deck and intersecting gables; balconies reduced to single upper deck, azimuth to north front, gablet shrunk. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
