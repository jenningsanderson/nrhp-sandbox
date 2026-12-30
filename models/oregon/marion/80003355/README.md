---
nrhp_ref: '80003355'
nrhp_refs_all:
- '80003355'
name: Zorn, Casper, Farmhouse
state: oregon
county: Marion
county_slug: marion
city: St. Paul
address: NE of St. Paul at 8448 Champoeg Rd., NE
gers_id: b51f63ef-7a90-4e4d-8863-1337004e7c18
status: finished
publishable: true
held_reason: null
lon: -122.88624663076924
lat: 45.24548341538461
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003355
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
source_script: pipeline/manual/80003355.py
model_file: models/oregon/marion/models-by-gers/b51f63ef-7a90-4e4d-8863-1337004e7c18.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.88624663076924
  lat: 45.24548341538461
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000a8e15b58b7b85ec0df4f8d976e9f464090824cd7b8b85ec0801942846e9f46402a4712ceb8b85ec04b96ee096d9f464094089e8cbbb85ec0e027b3e66c9f4640e8d8e66bbbb85ec0efe714e4679f4640066e9340b9b85ec0b3599a00689f46408907944db9b85ec06a172e066a9f46402b1f381db7b85ec02f89b3226a9f4640fc9a9b25b7b85ec0aba45f6c6b9f464044f174f8b5b85ec0221d797b6b9f464026aab706b6b85ec021fd9bbc6d9f464096a47c52b7b85ec08005d5ab6d9f4640a8e15b58b7b85ec0df4f8d976e9f4640
  bbox:
  - -122.8864471
  - 45.245358
  - -122.8861066
  - 45.2455625
  index_anchor_offset_m: 6.49
---

# 80003355 — Zorn, Casper, Farmhouse

NE of St. Paul at 8448 Champoeg Rd., NE, St. Paul, Marion County, Oregon.

Status **finished**. GERS `b51f63ef-7a90-4e4d-8863-1337004e7c18`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003355.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003355 — Zorn, Casper, Farmhouse (St. Paul)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/80003355-Text.pdf` / `80003355-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Farmhouse 2st clapboard 80ft long modified H, east front, flat-roof porches/veranda 42ft north, dark-green shutters 4/4 sash, ridge chimneys, 4st windmill tower beside; photos E/N site.

Model: bespoke `pipeline/manual/80003355.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `b51f63ef-7a90-4e4d-8863-1337004e7c18` (queue area 363 m2, height 7.318283557891846, floors None, score 75.3). Eave 6.8 m, total 9.6 m, 2 modelled storey(s), roof form `gable`, front compass 0deg. Per-edge opening panels and features (porch, chim2, towerWind) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/80003355.py`; packet `models/oregon/by-gers/b51f63ef-7a90-4e4d-8863-1337004e7c18/` (metadata.json + model.gltf only, 151668 bytes, sha256 a95ad3a1b45ddc7e...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: 42ft veranda absent; wide columned veranda + shutter band added.

Regenerated from bespoke `pipeline/manual/80003355.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
