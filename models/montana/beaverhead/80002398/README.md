---
nrhp_ref: '80002398'
nrhp_refs_all:
- '80002398'
name: Montana State Normal School
state: montana
county: Beaverhead
county_slug: beaverhead
city: Dillon
address: 710 S. Atlantic St.
gers_id: 4d22e24a-78fe-41ca-b212-3bf4c3c761ea
status: finished
publishable: true
held_reason: null
lon: -112.6402517
lat: 45.2089782
eave_height_m: 8.48
total_height_m: 23.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002398.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002398.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002398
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
  footprint_mismatch: 'MAJOR merged footprint: Overture polygon spans ~100x59m in local axes (u-48.9..51.1,
    v-38.6..20.6) including the 1925 library and link corridors. Sculpted evidence form is Old Main only
    (1897 block + corridor + 1907 addition + west library link, u-15..51 along NW front); library extensions
    left empty rather than fabricated to fill the polygon.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002398.py
model_file: models/montana/beaverhead/models-by-gers/4d22e24a-78fe-41ca-b212-3bf4c3c761ea.gltf
index: models/montana/beaverhead/index.yaml
anchor:
  lon: -112.64032085
  lat: 45.2089603
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000014000000dc572fd0ff285cc086657d14bf9a46406fc0424104295cc0a8ca5246b79a4640411a040c01295cc00f5ab4a5b39a4640e465f272fd285cc024b2b4f8b99a46401463f437fc285cc0a2630795b89a464079115c9bfc285cc0b4ba8be6b79a46406a2edc5ef7285cc04cee66fcb19a46401d273becf4285cc014c9fc48b69a4640eb0324f5f9285cc05ef23ff9bb9a4640c4680c29f5285cc0487da367c49a4640f5995885f2285cc0872c770bc99a4640340411f3f6285cc04fed670cce9a46408050cd9bf9285cc040c23060c99a4640e0302cdaf7285cc082ffad64c79a46409e0d5421f9285cc0425e0f26c59a4640320c0ee5fa285cc0531fed24c79a4640d8440b75fd285cc0ea1e7ea3c29a464020b58993fb285cc02c2ee983c09a4640ae2182bbfd285cc0171230babc9a4640dc572fd0ff285cc086657d14bf9a4640
  bbox:
  - -112.6408847
  - 45.2085567
  - -112.6398023
  - 45.2094131
  index_anchor_offset_m: 5.77
---

# 80002398 — Montana State Normal School

710 S. Atlantic St., Dillon, Beaverhead County, Montana.

Status **finished**. GERS `4d22e24a-78fe-41ca-b212-3bf4c3c761ea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002398.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- four-story structure, with a red brick exterior and stone foundation
- 79' x 68' (max.) section built in 1897 and an 88' x 94' (max.) 1907 addition
- addition is joined to the west side of the original section by a 20' x 30', three-story corridor
- octagonal tower is partially set out from the east end of the Hall's north facing front
- tower is 18' across, and has a tent style roof
- 1897 section has a centralized hip roof with three gabled ends

## Footprint mismatch

MAJOR merged footprint: Overture polygon spans ~100x59m in local axes (u-48.9..51.1, v-38.6..20.6) including the 1925 library and link corridors. Sculpted evidence form is Old Main only (1897 block + corridor + 1907 addition + west library link, u-15..51 along NW front); library extensions left empty rather than fabricated to fill the polygon.

## Gaps

- Footprint is merged Old Main + 1925 library + links; library volumes (u<-15, v<-7.7 local) left empty, not modeled
- Internal section boundaries along the NW front inferred from text dimensions + footprint notches; corridor front recess depth inferred
- Dormers: text says four, one per slope; three modeled (fourth on east hip slope omitted where tower crowds it)
- Heights by photo proportion (4 stories); Overture ML 8.48m rejected as too low, flagged
- Pointed arches approximated with arch + peak geometry; exact tracery not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
