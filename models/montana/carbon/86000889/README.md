---
nrhp_ref: '86000889'
nrhp_refs_all:
- '86000889'
name: House on Railroad Avenue
state: montana
county: Carbon
county_slug: carbon
city: Joliet
address: Railroad Ave.
gers_id: b6ee1793-2adf-4065-a6eb-3ef9f24d8826
status: finished
publishable: true
held_reason: null
lon: -108.97069179999998
lat: 45.4860738
eave_height_m: 4.83
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000889.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000889.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000889
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor/moderate: footprint 9.44x13.96m rectangle used as outer bounds; text plan
    26x28ft (7.9x8.5m) main block is narrower than the 9.44m facade width, so main block modeled at footprint
    width with rear gable wing filling the depth; manifest join confidence low/provisional.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000889.py
model_file: models/montana/carbon/models-by-gers/b6ee1793-2adf-4065-a6eb-3ef9f24d8826.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.97069179999998
  lat: 45.4860738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ae7e6c921f3e5bc0a1bc8fa339be46405ad6fd63213e5bc025cff57d38be46403df19c2d203e5bc08c3045b934be464091990b5c1e3e5bc038a27bd635be4640ae7e6c921f3e5bc0a1bc8fa339be4640
  bbox:
  - -108.970788
  - 45.485984
  - -108.970603
  - 45.486134
  index_anchor_offset_m: 1.71
---

# 86000889 — House on Railroad Avenue

Railroad Ave., Joliet, Carbon County, Montana.

Status **finished**. GERS `b6ee1793-2adf-4065-a6eb-3ef9f24d8826`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000889.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2 story square residence
- pyramidal hipped roof; steep pyramid roof has green wood shingles
- hipped roof dormer centered over facade and holds paired 1/1 doublehung window
- steep gable portico supported by a sweeping solid braces which sits on a brick wall
- brick chimney is centered on the exterior west side wall braced with iron rods
- intersecting gable extends to the north or rear

## Footprint mismatch

Minor/moderate: footprint 9.44x13.96m rectangle used as outer bounds; text plan 26x28ft (7.9x8.5m) main block is narrower than the 9.44m facade width, so main block modeled at footprint width with rear gable wing filling the depth; manifest join confidence low/provisional.

## Gaps

- Only one nomination photo (front/west oblique, looking north); rear wing and east elevation fenestration placement inferred from text
- West-wall window order (1/1 front, triple 6/6 rear) inferred; text does not state which side
- Eave 4.0m from text 13-ft walls overrides Overture ML 4.83m; apex 8.3m approx Overture total 8.5m
- Cobble retaining wall / raised setting not modeled (site feature)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
