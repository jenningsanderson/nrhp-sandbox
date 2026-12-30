---
nrhp_ref: '100006123'
nrhp_refs_all:
- '100006123'
name: Cook, Jacob H. and Etna M., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5631 SE Belmont St.
gers_id: f34a2de9-6d1b-4096-91d2-ccc9c2de86b2
status: finished
publishable: true
held_reason: null
lon: -122.60529315294119
lat: 45.51704517647059
eave_height_m: 9.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006123
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/100006123.py
model_file: models/oregon/multnomah/models-by-gers/f34a2de9-6d1b-4096-91d2-ccc9c2de86b2.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.60529315294119
  lat: 45.51704517647059
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000ffcf61bebca65ec0caa255d22fc24640c92fcdbebca65ec052f6f12b31c24640db69108bbda65ec0e7b5c82c31c24640e68af788bda65ec0402fdcb930c2464027bc04a7bea65ec017b02eb830c24640513bb2a8bea65ec03617c9682ec246409eec6646bfa65ec08915246c2ec24640f1eac149bfa65ec07e8747872cc2464081bf4ea0bea65ec0c048c3842cc24640167f25a1bea65ec025146c6d2bc246403bee4a81bba65ec0a89663682bc24640dcce0880bba65ec0724f57772cc246404de60e51bba65ec09cce04792cc246404de60e51bba65ec0e2fec8192fc24640dcce0880bba65ec089fb7e202fc24640656df882bba65ec04d254dcd2fc24640ffcf61bebca65ec0caa255d22fc24640
  bbox:
  - -122.6054253
  - 45.5169497
  - -122.6051829
  - 45.5171257
  index_anchor_offset_m: 3.7
---

# 100006123 — Cook, Jacob H. and Etna M., House

5631 SE Belmont St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f34a2de9-6d1b-4096-91d2-ccc9c2de86b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006123.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination not digitized; roof/side detail inferred from massing
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100006123 Jacob H. Cook House — REVIEW**

Status: **publishable**

Evidence: SUBSTITUTE Neoclassical Tuscan portico porch balconies.

Iteration (render1 -> render2, vs photos/text): Render1 cross volume high; lowered. Render2 vs substitute.

Gaps: Nomination not digitized.

Script: `pipeline/manual/100006123.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
