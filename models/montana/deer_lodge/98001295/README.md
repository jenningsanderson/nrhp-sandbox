---
nrhp_ref: '98001295'
nrhp_refs_all:
- '98001295'
name: Matheson, Duncan, House
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 1300 W. Third St.
gers_id: f87f73d4-41be-4113-8b0c-c358b245d1cd
status: finished
publishable: true
held_reason: null
lon: -112.97056712000001
lat: 46.13145696
eave_height_m: 3.82
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001295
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
  footprint_mismatch: 'Orientation interpretation: footprint 15.7x10.5m long axis NNE-SSW, so text compass
    (front south/east pop-out/north dormer) read rotated - front=ESE long facade, east gable=NNE short
    end. Footprint rectangle used as-is; pop-out/rear bay/deck project slightly beyond it. Heights by
    photo/span (eave 3.55 ridge 7.6 chimney 8.3), ML height 3.82 not used as total.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98001295.py
model_file: models/montana/deer_lodge/models-by-gers/f87f73d4-41be-4113-8b0c-c358b245d1cd.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.97056712000001
  lat: 46.13145696
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000007f2b7ef81e3e5cc0002a0b15d2104740c83fd8ce1c3e5cc05f4ce94fd1104740876aeff81b3e5cc01c4bb3d4d510474008b600231e3e5cc0bc28d599d61047407f2b7ef81e3e5cc0002a0b15d2104740
  bbox:
  - -112.9706403
  - 46.1313877
  - -112.9704573
  - 46.1315491
  index_anchor_offset_m: 1.9
---

# 98001295 — Matheson, Duncan, House

1300 W. Third St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `f87f73d4-41be-4113-8b0c-c358b245d1cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001295.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2-story Matheson Home
- side-gable bungalow
- original wood clapboard siding cladding the walls, and wood shingles covering the roof
- engaged front porch with rectangular wood columns on piers
- exposed rafter tails; knee braces; a shed-roofed pop-out window; and a prominent front-gabled dormer
- exterior brick fireplace chimney and an interior brick chimney piercing the north slope of the roof

## Footprint mismatch

Orientation interpretation: footprint 15.7x10.5m long axis NNE-SSW, so text compass (front south/east pop-out/north dormer) read rotated - front=ESE long facade, east gable=NNE short end. Footprint rectangle used as-is; pop-out/rear bay/deck project slightly beyond it. Heights by photo/span (eave 3.55 ridge 7.6 chimney 8.3), ML height 3.82 not used as total.

## Gaps

- Garage (Photos p.3, contributing) not modeled - separate building, no GERS footprint in manifest entry.
- Wall/roof colors inferred from B&W photo (light clapboard, dark shingles); no color source.
- Porch-back fenestration order along front is interpretation of text list; photo partly obscured by shrubs/tree.
- Rear deck simplified to slab; rear window positions inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
