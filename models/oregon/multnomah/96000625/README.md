---
nrhp_ref: '96000625'
nrhp_refs_all:
- '96000625'
name: Mackenzie, Dr. K. A. J. and Cora, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 615 NW 20th Ave.
gers_id: c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124
status: finished
publishable: true
held_reason: null
lon: -122.6927810852941
lat: 45.52728948235294
eave_height_m: 9.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000625
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000625.py
model_file: models/oregon/multnomah/models-by-gers/c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6927810852941
  lat: 45.52728948235294
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000002200000075adbd4f55ac5ec0ea3ccf447dc346409f2c6b5155ac5ec09624cff57dc346401c936a4455ac5ec0901fe0ff7dc34640daa3dc2255ac5ec0488787307ec34640878e780d55ac5ec02569ed6c7ec346401632570655ac5ec0a74709b07ec34640e6adba0e55ac5ec02a2625f37ec3464099e2602555ac5ec006088b2f7fc346406f91c54755ac5ec095f0845e7fc34640d4ccff5055ac5ec03ced3a657fc34640c8ab185355ac5ec0b3ef8ae07fc346400468a55a55ac5ec029907ea081c3464003e9071a58ac5ec0e19b018981c3464044aa831758ac5ec0fa2587f480c3464050c8cedb58ac5ec0e8e8a7ee80c346403e8befd558ac5ec0e81cf2857fc34640e43fee6c59ac5ec06b9fe9807fc346404f80176c59ac5ec0eef3ce577fc34640c0c52f6159ac5ec0de7aa8c87cc34640081c093458ac5ec0d875b9d27cc346409ddbdf3458ac5ec0f6189b0c7dc3464026d98fb957ac5ec0ded6cc107dc346409219b9b857ac5ec0eab298d87cc3464027c522e156ac5ec0256f25e07cc34640f1248ee156ac5ec0cc99ed0a7dc346409824e02156ac5ec07396a3117dc346406fa5322056ac5ec04f1ce5057dc34640bc708c0956ac5ec07f726fd97cc346407b81fee755ac5ec0254113bc7cc346401618b2ba55ac5ec0c005d9b27cc34640f26fe18a55ac5ec00eff44c07cc34640daff006b55ac5ec0256f25e07cc34640514a085655ac5ec01f98480e7dc3464075adbd4f55ac5ec0ea3ccf447dc34640
  bbox:
  - -122.6929581
  - 45.527243
  - -122.6926895
  - 45.5273934
  index_anchor_offset_m: 4.51
---

# 96000625 — Mackenzie, Dr. K. A. J. and Cora, House

615 NW 20th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000625.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000625 — Mackenzie, Dr. K. A. J. and Cora, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/96000625-Text.pdf` / `96000625-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Richardsonian Romanesque 3st stone/shingle 50x65ft, main gable N-S ridge, hip ell, slate dormers, round tower by west entrance, Roman arches/loggia, stone chimneys; photos front/tower.

Model: bespoke `pipeline/manual/96000625.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124` (queue area 287 m2, height 7.812077522277832, floors 2, score 75.2). Eave 9.6 m, total 14.6 m, 3 modelled storey(s), roof form `gable`, front compass 180deg. Per-edge opening panels and features (towerRound, dorm2, arch, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/96000625.py`; packet `models/oregon/by-gers/c5b089f4-53a9-4dc6-bb50-9a6a3b4a0124/` (metadata.json + model.gltf only, 182491 bytes, sha256 e1ca01021e9e940c...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: round tower by entrance and Roman-arch loggia weak; turret + arched loggia front added.

Regenerated from bespoke `pipeline/manual/96000625.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
