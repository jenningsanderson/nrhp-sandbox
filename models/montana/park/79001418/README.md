---
nrhp_ref: '79001418'
nrhp_refs_all:
- '79001418'
name: Rolfson House
state: montana
county: Park
county_slug: park
city: Livingston
address: W of Livingston on Bozeman Rd.
gers_id: 54248395-d473-4d51-9134-aaca11b70de4
status: finished
publishable: true
held_reason: null
lon: -110.67248334285715
lat: 45.66150754285714
eave_height_m: 3.45
total_height_m: 6.28
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001418
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 72 m2 irregular hexagon (ML), 8.5m from NRHP point; notch plausibly the
    filled-in former porch / rear porch. No nomination dimensions; size plausible for tall stone house.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79001418.py
model_file: models/montana/park/models-by-gers/54248395-d473-4d51-9134-aaca11b70de4.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.67248334285715
  lat: 45.66150754285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000002b46a7f809ab5bc04e1ab4a1acd4464001b0f0e409ab5bc08a8e8939add446400c1357df0aab5bc0b96e4a79add446407dcb9c2e0bab5bc0a31e4718abd446402b1b310e09ab5bc04963b48eaad44640e4f8a1d208ab5bc0907f0b57acd446402b46a7f809ab5bc04e1ab4a1acd44640
  bbox:
  - -110.6725575
  - 45.661455
  - -110.6724135
  - 45.661544
  index_anchor_offset_m: 15.01
---

# 79001418 — Rolfson House

W of Livingston on Bozeman Rd., Livingston, Park County, Montana.

Status **finished**. GERS `54248395-d473-4d51-9134-aaca11b70de4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001418.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 72 m2 irregular hexagon (ML), 8.5m from NRHP point; notch plausibly the filled-in former porch / rear porch. No nomination dimensions; size plausible for tall stone house.

## Gaps

- Stone block coursing, rail lintel, etched transom not modeled
- North dormer-gable placement inferred from text (photo is front only)
- Sandstone/shingle colours estimated (B/W photo)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79001418 Rolfson House - manual review**

Sources actually read/viewed: Text p.59; Photos p.1 front elevation looking northeast.
Nomination Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001418.pdf
Nomination Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001418.pdf
Script: pipeline/manual/79001418.py (bespoke; _batch2_builder footprint-rooted)
Renders: render1, render2 ()

### Render vs photo iteration
Render1: north dormer-gables floated detached. Render2/3: dormers inset into north slope. Tall stone mass, steep shingled roof, south cross-gable + attic window, window-door-window front, rear shed porch match photo/text four-gable description. Total height anchored to Overture 6.28m.

Remaining gaps/mismatch: see bestModel.gaps and bestModel.footprintMismatch in
models/montana/by-gers/<gers>/metadata.json. Colours estimated where photos are
B/W and text is silent. No photo textures, no generic generator.

### Independent review (render3) — FIXED/PASS

Render2 fan roof + centred cross-gable + invented tall brick chimney; totalHeight 6.83 contradicted heightSource ridge 6.28. Rebuilt main E-W prism roof (west gable), cross-gable moved toward east end of south front with small attic window (Photo p.1, pale shingle), chimney removed (none in text/photo), total=ridge 6.28m, panel openings. Render3 (az-20) vs Photo p.1: window-door-window front, cross-gable right, steep roof match. North gables/porch remain text-inferred.
Renders: render3 added; metadata iterations/renders/bytes updated by rerun.
