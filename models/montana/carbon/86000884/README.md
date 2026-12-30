---
nrhp_ref: '86000884'
nrhp_refs_all:
- '86000884'
name: Fire Hall
state: montana
county: Carbon
county_slug: carbon
city: Joliet
address: Main St.
gers_id: fbcc165d-3bbc-4282-98fd-2e8cdffdaf75
status: finished
publishable: true
held_reason: null
lon: -108.97015117999999
lat: 45.48463554
eave_height_m: 6.39
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000884.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000884.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000884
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
  footprint_mismatch: 'Minor: OSM rectangle followed; east shed addition extends ~0.8m past footprint;
    heights inferred from photo vs ML 6.39m.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000884.py
model_file: models/montana/carbon/models-by-gers/fbcc165d-3bbc-4282-98fd-2e8cdffdaf75.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.97015117999999
  lat: 45.48463554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 010300000001000000050000008934e0e2173e5bc01ae725b506be464007a74fbc143e5bc0de38ce1209be4640549d1f90153e5bc0b99e32480bbe4640d62ab0b6183e5bc0f54c8aea08be46408934e0e2173e5bc01ae725b506be4640
  bbox:
  - -108.9702584
  - 45.4845797
  - -108.9700156
  - 45.4847193
  index_anchor_offset_m: 1.9
---

# 86000884 — Fire Hall

Main St., Joliet, Carbon County, Montana.

Status **finished**. GERS `fbcc165d-3bbc-4282-98fd-2e8cdffdaf75`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000884.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular wood frame structure has a daylight basement
- detached one story building, it is cladded with white shiplap siding on three sides
- Corner boards are present and a vertical wood batten divides the horizontal cladding in half on the side walls
- gable roof is clipped on the west end to accomodate the bell tower
- flared eaves enclosed with beaded soffit, green asbestos shingles over the original wood shingles
- bell tower is centered on the clipped gable end. It is has a square shape and a low pyramidal hipped roof with flared eaves

## Footprint mismatch

Minor: OSM rectangle followed; east shed addition extends ~0.8m past footprint; heights inferred from photo vs ML 6.39m.

## Gaps

- Heights inferred from photo proportions (door/tower scale); ML 6.39m treated as roof-zone height, manifest total 11.42m matches tower.
- East shed addition extends ~0.8m beyond OSM footprint east end; footprint otherwise followed (17.0x9.2m, rotated 28deg).
- North wall fenestration inferred (text: original double-hung frames retained north); photo shows south+west only.
- Clock face modelled on south tower shaft per photo dark panel; exact face detail not legible.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
