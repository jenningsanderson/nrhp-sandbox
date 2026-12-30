---
nrhp_ref: '99000783'
nrhp_refs_all:
- '99000783'
name: Smith, James Alexander, and Elmarion, Barn and Lame--Smith House
state: oregon
county: Linn
county_slug: linn
city: Halsey
address: 28020 Powerline Rd.
gers_id: 73eb79d7-d924-4360-bff5-3803e1b0e405
status: finished
publishable: true
held_reason: null
lon: -123.11953125454546
lat: 44.40537314545455
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000783.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000783.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000783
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
source_script: pipeline/manual/99000783.py
model_file: models/oregon/linn/models-by-gers/73eb79d7-d924-4360-bff5-3803e1b0e405.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.11953125454546
  lat: 44.40537314545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000005d22cd0ea7c75ec052c94adddf334640be61eccea4c75ec0703e1af3df334640117750e4a4c75ec05bc1806fe4334640f9ecca78a5c75ec0de43786ae4334640164b917ca5c75ec0375b2f3ce5334640bdb7d8a3a6c75ec0a9a04731e53346404656c8a6a6c75ec0b49080d1e5334640da571ea4a7c75ec04f5546c8e53346402d3f7095a7c75ec05061b6aee2334640ab1b391ca7c75ec0391fe8b2e23346405d22cd0ea7c75ec052c94adddf334640
  bbox:
  - -123.119607
  - 44.4052693
  - -123.1194341
  - 44.405451
  index_anchor_offset_m: 1.26
---

# 99000783 — Smith, James Alexander, and Elmarion, Barn and Lame--Smith House

28020 Powerline Rd., Halsey, Linn County, Oregon.

Status **finished**. GERS `73eb79d7-d924-4360-bff5-3803e1b0e405`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000783.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000783 — Smith, James Alexander, and Elmarion, Barn and Lame--Smith House (Halsey)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/99000783-Text.pdf, 99000783-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: Smith Barn 40x60ft timber frame, vertical siding gray white trim, medium gable N-S axis, cupolas cross-gable, lean-to; photo white/gray barn cupolas

Model: bespoke `pipeline/manual/99000783.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 219 m2, GERS `73eb79d7-d924-4360-bff5-3803e1b0e405`).
Eave 5.2 m, total 8.6 m, roof `gable`, floors/opening rows 2,
front azimuth ~178deg. Features written in script: cupolas.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: cupolas moved onto N-S ridge (render1 off-ridge). Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/99000783.py`; packet `models/oregon/by-gers/73eb79d7-d924-4360-bff5-3803e1b0e405/model.gltf` +
`metadata.json` (78730 bytes, sha256 991367b35110…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000783-Text.pdf`), nomination photos viewed (`99000783-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: cupolas read as flattened hats and lean-to/big barn doors missing; taller louvered cupolas with cross-gable caps, lean-to shed and large sliding barn door added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
