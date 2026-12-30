---
nrhp_ref: '86000065'
nrhp_refs_all:
- '86000065'
name: First Presbyterian Church
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 215 Fifth Ave. S
gers_id: 8f8d3afd-1a28-44d2-9aba-97e36e60f71d
status: finished
publishable: true
held_reason: null
lon: -109.42638707647059
lat: 47.06341848823529
eave_height_m: 6.5
total_height_m: 13.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000065
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000065.py
model_file: models/montana/fergus/models-by-gers/8f8d3afd-1a28-44d2-9aba-97e36e60f71d.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.42638707647059
  lat: 47.06341848823529
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000110000008966f915465b5bc0a0d8afe0238847408244c99a475b5bc0750b13fc258847408b3963f34c5b5bc0089c5bd71e884740c14c254d4d5b5bc0145e82531f884740bf29ac54505b5bc0102384471b884740979cc9ed4d5b5bc0a08db7f017884740f6a79e164d5b5bc00b3e721019884740f17ad56f4b5b5bc012633ec5168847401c768478495b5bc0c3d32b65198847404bdddfea4a5b5bc0bc523b681b8847408c14257c4a5b5bc00f09dffb1b884740ebebaf0d4b5b5bc02d6409c61c88474034a4e59b485b5bc0d282610a20884740177a692f475b5bc03e3f8c101e884740fbb1497e445b5bc030b374aa21884740421658b6455b5bc02fdb4e5b238847408966f915465b5bc0a0d8afe023884740
  bbox:
  - -109.426778
  - 47.0631949
  - -109.4260555
  - 47.0636592
  index_anchor_offset_m: 9.1
---

# 86000065 — First Presbyterian Church

215 Fifth Ave. S, Lewistown, Fergus County, Montana.

Status **finished**. GERS `8f8d3afd-1a28-44d2-9aba-97e36e60f71d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1912 cut stone church and more recently completed brick wing addition
- high square sanctuary, intersecting wood shingle gable roofs; south corner three-story square crennelated bell tower, two dressed stone string courses
- gables shouldered (crow steps); engaged buttresses with dressed stone weathering caps; oculus windows near apex of gable end walls
- windows all gothic arches, splayed dressed jambs, stained leaded glass; dressed cornice with dentils on flat roof wing at north corner; exposed rafter ends
- vestibule of cut stone on southeast wall; basement windows wood
- brick wing one-story Norman brick, wood shake hat roof (low slope hip with monitor), undercut fascia with vertical battens, random small fixed lites southeast, vertical casement/fixed elsewhere

## Gaps

- Footprint is whole complex (54.8x51.3m, courtyard notch); stone/brick zone split inferred from outline steps + photos (stone SW square, brick north strip + east hat-roof leg), flagged not surveyed.
- No Overture height; heights photo-scaled. Match provisional (NRHP point >50m despite exact address/name).
- Brick wing walls and shake roofs share roof material (4-material palette); fascia trim separates. Plywood storage shed at back not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
