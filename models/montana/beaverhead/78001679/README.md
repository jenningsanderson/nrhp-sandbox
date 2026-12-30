---
nrhp_ref: '78001679'
nrhp_refs_all:
- '78001679'
name: Dillon City Library
state: montana
county: Beaverhead
county_slug: beaverhead
city: Dillon
address: 121 S. Idaho St.
gers_id: 4cca3563-b58b-4aff-9fd5-7e6c7fb6f7e5
status: finished
publishable: true
held_reason: null
lon: -112.637836275
lat: 45.216436275
eave_height_m: 6.73
total_height_m: 12.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001679.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001679.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001679
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001679.py
model_file: models/montana/beaverhead/models-by-gers/4cca3563-b58b-4aff-9fd5-7e6c7fb6f7e5.gltf
index: models/montana/beaverhead/index.yaml
anchor:
  lon: -112.637836275
  lat: 45.216436275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000008000000a60c1cd0d2285cc0327216f6b49b46405e2c0c91d3285cc08b89cdc7b59b464046b6f3fdd4285cc00fd07d39b39b46403b8a73d4d1285cc0ca8b4cc0af9b4640849ecdaacf285cc0a4198ba6b39b46400c9645bcd0285cc01b0236d6b49b4640eeec2b0fd2285cc09146054eb69b4640a60c1cd0d2285cc0327216f6b49b4640
  bbox:
  - -112.638
  - 45.216301
  - -112.637675
  - 45.216501
  index_anchor_offset_m: 9.13
---

# 78001679 — Dillon City Library

121 S. Idaho St., Dillon, Beaverhead County, Montana.

Status **finished**. GERS `4cca3563-b58b-4aff-9fd5-7e6c7fb6f7e5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001679.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story stone structure with its steep gable and hip roof, octagonal tower and gable-roofed projecting vestibule
- buff colored rough faced granite laid in broken ashlar walls; foundation walls are coursed ashlar to the water table above grade
- front of the building (southeast facade) has a steep gable roof with the projecting vestibule or entry located on the northeast
- entry door, raised a half-flight of steps, is recessed in a semi-circular arch framed by dressed stone trim that rests upon single columns
- octagonal tower having a steep octagonal roof terminating in a metal capping ball
- upper portion of the tower double hung windows with semi-circular heads and voussoir stones

## Gaps

- FOOTPRINT: OSM L-shape (rotated 52deg, simplified) followed for main block + NE wing; tower/vestibule placed inside NE step per text/photo, exact plan inferred.
- Heights inferred from photo proportions (ML 6.73m); NW gable fenestration mirrors front per text, unseen in photo.
- Voussoirs/carved coping stones/polished columns simplified; buff granite from text (B/W photo).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
