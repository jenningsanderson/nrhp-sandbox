---
nrhp_ref: '87001836'
nrhp_refs_all:
- '87001836'
name: Bozeman Sheet Metal Works
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 26 S. Grand
gers_id: b9bcce27-7af6-4160-9eae-e8d9504a6e68
status: finished
publishable: true
held_reason: null
lon: -111.03983955999999
lat: 45.67858582
eave_height_m: 4.8
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001836.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001836.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001836
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001836.py
model_file: models/montana/gallatin/models-by-gers/b9bcce27-7af6-4160-9eae-e8d9504a6e68.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03983955999999
  lat: 45.67858582
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000000c4169038bc25bc0c63ab077dad64640c563f5fd8ac25bc083f7faffddd64640405c284f8fc25bc03b31900cded64640bdd930548fc25bc07e744584dad646400c4169038bc25bc0c63ab077dad64640
  bbox:
  - -111.0399981
  - 45.6785421
  - -111.0397334
  - 45.6786514
  index_anchor_offset_m: 2.37
---

# 87001836 — Bozeman Sheet Metal Works

26 S. Grand, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `b9bcce27-7af6-4160-9eae-e8d9504a6e68`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001836.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- small one-story brick commercial structure has a rectangular plan and a flat-roof
- curved marquee and corner display window, horizontally striped parapet
- central display window and flanking tiled piers which lean outward toward the sidewalk
- sheet metal in black with raw aluminum ribbing at the apron, awning, and parapet levels
- roof supports in front are finished in black glazed tile with white mortar
- door itself is a 2-light aluminum door

## Gaps

- Side/rear window positions inferred (only west facade photographed)
- Later tenant sign modeled as blank panel with abstract bars; lettering not reproduced
- Leaning-pier angle and curved-window radius estimated from single straight-on photo
- Grooved sheet-metal texture represented by rib geometry only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
