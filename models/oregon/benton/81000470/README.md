---
nrhp_ref: '81000470'
nrhp_refs_all:
- '81000470'
name: Taylor, Jack, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 806 SW 5th St.
gers_id: c4b17be0-fea6-45aa-9eb2-2271d67584cf
status: finished
publishable: true
held_reason: null
lon: -123.26698137142856
lat: 44.557856685714285
eave_height_m: 3.5
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000470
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
source_script: pipeline/manual/81000470.py
model_file: models/oregon/benton/models-by-gers/c4b17be0-fea6-45aa-9eb2-2271d67584cf.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26698137142856
  lat: 44.557856685714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000008a9f104b14d15ec06bef5355684746404d1c2f9317d15ec06a172e066a474640bed474e217d15ec0fa3372cc68474640dcf0bbe916d15ec09b73f04c6847464095cb907417d15ec01f44d72a66474640b4322b2515d15ec0149c55fa644746408a9f104b14d15ec06bef535568474640
  bbox:
  - -123.2670828
  - 44.5577691
  - -123.2668636
  - 44.5579231
  index_anchor_offset_m: 2.67
---

# 81000470 — Taylor, Jack, House

806 SW 5th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `c4b17be0-fea6-45aa-9eb2-2271d67584cf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000470.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000470 — Taylor, Jack, House (Corvallis)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/81000470-Text.pdf` / `81000470-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Concrete-block bungalow 1st ~35ft sq rock-faced block, hip overhang exposed rafters, wrap veranda E+N tapered Tuscan columns on block pedestals, beveled NE door; photos E+N.

Model: bespoke `pipeline/manual/81000470.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `c4b17be0-fea6-45aa-9eb2-2271d67584cf` (queue area 166 m2, height 4.252103328704834, floors None, score 75.7). Eave 3.5 m, total 5.6 m, 1 modelled storey(s), roof form `hip`, front compass 0deg. Per-edge opening panels and features (porch, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/81000470.py`; packet `models/oregon/by-gers/c4b17be0-fea6-45aa-9eb2-2271d67584cf/` (metadata.json + model.gltf only, 48504 bytes, sha256 ad84ca2190bbe4e1...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: wrap veranda on block pedestals token-sized; full columned veranda added.

Regenerated from bespoke `pipeline/manual/81000470.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
