---
nrhp_ref: '79001401'
nrhp_refs_all:
- '79001401'
name: Masonic Temple
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 322 W. Broadway St.
gers_id: 721f9c32-68b6-4547-89a5-58550d520f43
status: finished
publishable: true
held_reason: null
lon: -109.42785322
lat: 47.06557932
eave_height_m: 8.57
total_height_m: 12.84
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001401
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: rotated Overture rectangle 15.0m SE front x 27.8m deep matches 50x90ft lot
    in S7; used as-is, freestanding arch projects 0.85m SE of front face per photo.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001401.py
model_file: models/montana/fergus/models-by-gers/721f9c32-68b6-4547-89a5-58550d520f43.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.42785322
  lat: 47.06557932
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000c36d23545f5b5bc0c73258cc63884740bbcc5598635b5bc0dc0022b369884740c6cd5fd7655b5bc07ed646866688474039c65fa4615b5bc0347ff1b160884740c36d23545f5b5bc0c73258cc63884740
  bbox:
  - -109.4280909
  - 47.0654509
  - -109.4276934
  - 47.0657257
  index_anchor_offset_m: 3.09
---

# 79001401 — Masonic Temple

322 W. Broadway St., Lewistown, Fergus County, Montana.

Status **finished**. GERS `721f9c32-68b6-4547-89a5-58550d520f43`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001401.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached three-story (and basement) Masonic Temple Building
- rectangular block that occupies most of its 90' x 50' lot
- Light gray rock faced sandstone (quarried locally) is the predominant material
- free standing entranceway expressed as a Roman arch order; two square columnar shafts with champherred edges are surmounted by Corinthian capitols and support a smooth ashlar arch
- arch is centered by a prominant bracketed keystone inscribed with the Masonic emblem
- two story "colossal" ionic pilasters unite the function of the upper stories

## Footprint mismatch

Minor: rotated Overture rectangle 15.0m SE front x 27.8m deep matches 50x90ft lot in S7; used as-is, freestanding arch projects 0.85m SE of front face per photo.

## Gaps

- Height: Overture 8.57m rejected for 3 stories + frieze/cornice/parapet; cornice 11.5m/parapet 12.84m by photo proportion, not surveyed.
- Only one nomination photo (corner view); NE/rear elevations inferred from SW side + S7.
- Frieze inscription/signage represented as bands, no lettering; Corinthian/Ionic capitals simplified.
- Storefront grill frieze represented as light band (buff siding in photo).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
