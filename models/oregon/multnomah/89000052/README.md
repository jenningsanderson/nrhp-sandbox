---
nrhp_ref: '89000052'
nrhp_refs_all:
- '89000052'
name: Gaston, Joseph, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1960 S.W. Sixteenth Ave.
gers_id: fcec4924-018a-4541-87b3-9117a6b7e543
status: finished
publishable: true
held_reason: null
lon: -122.69283831818183
lat: 45.5118467
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000052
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
source_script: pipeline/manual/89000052.py
model_file: models/oregon/multnomah/models-by-gers/fcec4924-018a-4541-87b3-9117a6b7e543.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69283831818183
  lat: 45.5118467
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000008d4bb09355ac5ec0577e744584c14640abac12d154ac5ec0506d156987c14640fcc973d858ac5ec0847a9f4f89c14640c0c293275aac5ec0c83956ce83c14640cce6165f59ac5ec02eeb596b83c146403d714a8a59ac5ec0058651b582c14640c7b94db857ac5ec01db4b2d881c146409e0c8e9257ac5ec06a65677682c1464086b652be56ac5ec0cf166b1382c1464027dfc72c56ac5ec06f1c678984c146408d4bb09355ac5ec0577e744584c14640
  bbox:
  - -122.6930026
  - 45.5117751
  - -122.6926768
  - 45.5120029
  index_anchor_offset_m: 6.02
---

# 89000052 — Gaston, Joseph, House

1960 S.W. Sixteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fcec4924-018a-4541-87b3-9117a6b7e543`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000052.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000052 — Gaston, Joseph, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/89000052-Text.pdf, 89000052-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2.5st Bungalow/Craftsman, voluminous bellcast gable + minor hip, gabled dormer primary north facade, wood shingles, Camas sandstone base, open front porch, 3 chimneys; photo steep gable dark shingles porch

Model: bespoke `pipeline/manual/89000052.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 399 m2, GERS `fcec4924-018a-4541-87b3-9117a6b7e543`).
Eave 7.0 m, total 11.2 m, roof `gable`, floors/opening rows 3,
front azimuth ~18deg. Features written in script: porch, dormers:1, stonebase, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000052.py`; packet `models/oregon/by-gers/fcec4924-018a-4541-87b3-9117a6b7e543/model.gltf` +
`metadata.json` (186435 bytes, sha256 da011e04385f…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000052-Text.pdf`), nomination photos viewed (`89000052-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: voluminous bellcast front gable and third chimney were missing (render2 flat 3-row block); dominant front gable, open porch posts and third chimney added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
