---
nrhp_ref: '94000909'
nrhp_refs_all:
- '94000909'
name: Roose--Eckelberry House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 146 Third Ave. W.
gers_id: f4a69179-0577-4b9e-8b34-ae08ac968894
status: finished
publishable: true
held_reason: null
lon: -114.31801519999999
lat: 48.1961658
eave_height_m: 5.69
total_height_m: 8.32
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000909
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
  footprint_mismatch: Overture footprint is a 21.0x10.1m rectangle, long for the bungalow form in photos;
    taken as house envelope including engaged front porch and rear portion. Rear garages (Photos pp.9,11)
    are separate resources outside this footprint and not modeled. Overture 8.32m kept as ridge; ML eave
    5.69m reinterpreted, main eave 3.9m for 1-story + dormered upper by photo proportion.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000909.py
model_file: models/montana/flathead/models-by-gers/f4a69179-0577-4b9e-8b34-ae08ac968894.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31801519999999
  lat: 48.1961658
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000007e5704ff5b945cc0a5a0db4b1a19484044db317557945cc0c2853c821b194840c1e270e657945cc0020d36751e194840e31c75745c945cc0e527d53e1d1948407e5704ff5b945cc0a5a0db4b1a194840
  bbox:
  - -114.318143
  - 48.196115
  - -114.317838
  - 48.196242
  index_anchor_offset_m: 2.31
---

# 94000909 — Roose--Eckelberry House

146 Third Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `f4a69179-0577-4b9e-8b34-ae08ac968894`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000909.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- excellent example of the Craftsman style
- windows are eight-over-one-light wooden double-hung units
- original siding was probably both narrow-reveal clapboard and wood shingles; it has been replaced with asbestos shingles
- basement is coursed native rock
- molded concrete block garage that was built by 1927

## Footprint mismatch

Overture footprint is a 21.0x10.1m rectangle, long for the bungalow form in photos; taken as house envelope including engaged front porch and rear portion. Rear garages (Photos pp.9,11) are separate resources outside this footprint and not modeled. Overture 8.32m kept as ridge; ML eave 5.69m reinterpreted, main eave 3.9m for 1-story + dormered upper by photo proportion.

## Gaps

- S7 is sparse: dormer/porch/bay form is from photos, exact bay counts on unseen stretches inferred
- Rear garages not modeled (separate footprint/resources)
- 8-over-1 sash glazing simplified to mullion geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml._
