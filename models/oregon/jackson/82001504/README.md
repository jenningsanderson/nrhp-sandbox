---
nrhp_ref: '82001504'
nrhp_refs_all:
- '82001504'
name: Clark, Frank Chamberlain, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 1917 E. Main St.
gers_id: 98e11ff1-76ec-4b44-8374-a7ad814f54ef
status: finished
publishable: true
held_reason: null
lon: -122.84699613636363
lat: 42.328556999999996
eave_height_m: 6.5
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001504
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
source_script: pipeline/manual/82001504.py
model_file: models/oregon/jackson/models-by-gers/98e11ff1-76ec-4b44-8374-a7ad814f54ef.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.84699613636363
  lat: 42.328556999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000fcb1a43737b65ec08f7ba98e0b2a4540b6e0a01834b65ec0e27904920b2a45404ba0771934b65ec09aad612b0d2a4540fd474b8a34b65ec005ee8a2a0d2a45409207228b34b65ec08df96f140f2a45407539ca6633b65ec022b946150f2a454009f9a06733b65ec05622f543112a4540b5da68a535b65ec098e37041112a454056bb26a435b65ec0c382fb010f2a45402531523937b65ec099034e000f2a4540fcb1a43737b65ec08f7ba98e0b2a4540
  bbox:
  - -122.8471206
  - 42.3284777
  - -122.8468873
  - 42.3286519
  index_anchor_offset_m: 3.51
---

# 82001504 — Clark, Frank Chamberlain, House

1917 E. Main St., Medford, Jackson County, Oregon.

Status **finished**. GERS `98e11ff1-76ec-4b44-8374-a7ad814f54ef`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001504.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001504 — Clark, Frank Chamberlain, House (Medford)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/82001504-Text.pdf` / `82001504-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Colonial Revival 2.5st shingle 30x45ft+ell+garage wing in footprint, south 5-bay facade, Ionic pedimented portico, rubble chimney west; photos S+E/S.

Model: bespoke `pipeline/manual/82001504.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `98e11ff1-76ec-4b44-8374-a7ad814f54ef` (queue area 254 m2, height 6.106525421142578, floors None, score 75.8). Eave 6.5 m, total 9.4 m, 2 modelled storey(s), roof form `gable`, front compass -90deg. Per-edge opening panels and features (portico, chim, dorm2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/82001504.py`; packet `models/oregon/by-gers/98e11ff1-76ec-4b44-8374-a7ad814f54ef/` (metadata.json + model.gltf only, 120262 bytes, sha256 8848c8fe19cbb969...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: Ionic pedimented portico read as door hood; two-storey columned portico + cornice band added.

Regenerated from bespoke `pipeline/manual/82001504.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
