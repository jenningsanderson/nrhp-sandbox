---
nrhp_ref: '80002403'
nrhp_refs_all:
- '80002403'
name: Baker, I. G., House
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 1604 Front St.
gers_id: 705f6643-e338-440a-abbb-5fafc82ecc85
status: finished
publishable: true
held_reason: null
lon: -110.6663303
lat: 47.8188604
eave_height_m: 8.05
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002403
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: rotated footprint rectangle 13.7x12.8m fits 46ft front and depth incl. portico/rear
    porch, but SE edge is irregular ML outline; model is regular 14.0x11.6m house + portico aligned to
    NE front edge (144.8deg), front NE to Front St.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002403.py
model_file: models/montana/chouteau/models-by-gers/705f6643-e338-440a-abbb-5fafc82ecc85.gltf
index: models/montana/chouteau/index.yaml
---

# 80002403 — Baker, I. G., House

1604 Front St., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `705f6643-e338-440a-abbb-5fafc82ecc85`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002403.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story four-room rectangular building of adobe covered with clapboard siding
- 46 feet long by 38 feet wide
- four windows across the front with a door in the center
- leanto or catslide gabled roof
- front portico extends almost across the front supported by four columns with a shed roof
- enclosed rear porch four feet wide has been added across the entire back

## Footprint mismatch

Minor: rotated footprint rectangle 13.7x12.8m fits 46ft front and depth incl. portico/rear porch, but SE edge is irregular ML outline; model is regular 14.0x11.6m house + portico aligned to NE front edge (144.8deg), front NE to Front St.

## Gaps

- Overture ML height 8.05m rejected for one-story house (adjacent building in p.1); eave 3.35/ridge 5.55/rear eave 2.55 by photo proportion
- Rear enclosed-porch fenestration inferred (no rear photo); south end window inferred, north end plain per p.3
- Left extension modeled as slight front projection per S7; exact plan not in photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
