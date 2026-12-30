---
nrhp_ref: '82001506'
nrhp_refs_all:
- '82001506'
name: Nininger, Amos and Vera, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 80 Hargadine St.
gers_id: d22edcda-a2e0-49b5-b1ed-529476b79e7c
status: finished
publishable: true
held_reason: null
lon: -122.71480614
lat: 42.1954222
eave_height_m: 4.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001506
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge
    second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/82001506.py
model_file: models/oregon/jackson/models-by-gers/d22edcda-a2e0-49b5-b1ed-529476b79e7c.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71480614
  lat: 42.1954222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000050000006907b710bfad5ec065abcb290119454028d6a9f2bdad5ec0d396845506194540b0e18edcbfad5ec0dfe2e13d07194540f1129cfac0ad5ec070f72812021945406907b710bfad5ec065abcb2901194540
  bbox:
  - -122.7149035
  - 42.195348
  - -122.7147185
  - 42.1955335
  index_anchor_offset_m: 2.09
---

# 82001506 — Nininger, Amos and Vera, House

80 Hargadine St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `d22edcda-a2e0-49b5-b1ed-529476b79e7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001506.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Oversize merges outbuilding/yard mass, assumptive

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001506 — Nininger, Amos and Vera, House (Ashland)**

Verdict: held (pending separate reviewer)
Held reason: Footprint 186m2 rectangle 18.3x10.1m vs documented 30x50ft (139m2) incl veranda; oversize merges outbuilding/yard mass, needs rematch

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/82001506-Text.pdf` / `82001506-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Tudor Bungalow concrete block 1.5st 30x50ft incl veranda, longitudinal gable+cross gables, double-tier wrap veranda NE block piers, half-timber stucco gables, 3 chimneys; photos historic/E.

Model: bespoke `pipeline/manual/82001506.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `d22edcda-a2e0-49b5-b1ed-529476b79e7c` (queue area 186 m2, height 7.015679836273193, floors None, score 75.1). Eave 4.6 m, total 7.8 m, 2 modelled storey(s), roof form `gable`, front compass 0deg. Per-edge opening panels and features (porch2, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/82001506.py`; packet `models/oregon/by-gers/d22edcda-a2e0-49b5-b1ed-529476b79e7c/` (metadata.json + model.gltf only, 91716 bytes, sha256 9f7a0040863dda6b...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review (footprint mismatch retained; needs rematch).

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: held: double-tier wrap veranda absent; two-tier columned veranda added, hold retained.

Regenerated from bespoke `pipeline/manual/82001506.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
