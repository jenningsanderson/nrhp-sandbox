---
nrhp_ref: '94000874'
nrhp_refs_all:
- '94000874'
name: Boyd's Shop
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 227 First St. W.
gers_id: 31ee7744-5f16-4fdc-879e-a2fe81a14967
status: finished
publishable: true
held_reason: null
lon: -114.3173971
lat: 48.19732502
eave_height_m: 3.98
total_height_m: 6.61
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000874
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Interpretation: OSM/Overture rotated rectangle 8.95x24.2m traced as one outline;
    modeled as main block (east 7.05m) + west shed addition (1.9m, rear 60%) inside it. If traced outline
    is main block only, addition should project west of footprint and false front is full 8.95m wide.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000874.py
model_file: models/montana/flathead/models-by-gers/31ee7744-5f16-4fdc-879e-a2fe81a14967.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.3173971
  lat: 48.19732502
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000635327e50945cc0d419ceeb3e194840de488f954e945cc021cb82893f194840b36785d84f945cc0ac53e57b46194840dc5328c151945cc05fa230de451948400635327e50945cc0d419ceeb3e194840
  bbox:
  - -114.3174899
  - 48.1972327
  - -114.3172964
  - 48.1974635
  index_anchor_offset_m: 2.57
---

# 94000874 — Boyd's Shop

227 First St. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `31ee7744-5f16-4fdc-879e-a2fe81a14967`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000874.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- front-gabled wood frame shop building with a false front
- shiplap siding on the front and pressed metal in a brick pattern on the sides and rear
- The rafter tails are exposed, and a row of windows on the east side has been covered
- shed-roofed addition on the west side of the building that is metal-clad
- front door is a sliding garage door on an outside track, and it has a person-sized door cut into it
- one-story wood frame with a gabled roof and a false front

## Footprint mismatch

Interpretation: OSM/Overture rotated rectangle 8.95x24.2m traced as one outline; modeled as main block (east 7.05m) + west shed addition (1.9m, rear 60%) inside it. If traced outline is main block only, addition should project west of footprint and false front is full 8.95m wide.

## Gaps

- Ridge height 5.85m by photo proportion (no dimension in text); stove pipes rise to 6.9m above false-front total
- Ghost lettering east/west and sign text not reproduced (blank sign board + faded band only)
- Main/addition split inside traced footprint is interpretation (see footprintMismatch)
- Interior/rear door positions partly inferred from NW/NE photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
