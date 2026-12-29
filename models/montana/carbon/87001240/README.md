---
nrhp_ref: '87001240'
nrhp_refs_all:
- '87001240'
name: Heatherington Boarding House
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 209 E. Broadway
gers_id: 4f7f798f-3d95-4f05-b572-ba4e5ac9559c
status: finished
publishable: true
held_reason: null
lon: -108.9120478
lat: 45.2959602
eave_height_m: 2.55
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001240
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001240.py
model_file: models/montana/carbon/models-by-gers/4f7f798f-3d95-4f05-b572-ba4e5ac9559c.gltf
index: models/montana/carbon/index.yaml
---

# 87001240 — Heatherington Boarding House

209 E. Broadway, Bridger, Carbon County, Montana.

Status **finished**. GERS `4f7f798f-3d95-4f05-b572-ba4e5ac9559c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001240.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 816 sq. ft. - 624 second story - 32 sq. ft. enclosed porch
- Pier & posts foundation, frame wall construction, single siding exterior. Gable roof, wood shingle roofing
- two story, gable roofed, rectangular structure with a central, interior, corbelled brick chimney
- small, shed roofed addition is appended to the rear of the structure and may have been original to the building
- boarding house is sheathed with novelty siding. The roof is covered with asphalt shingles
- gable end of the boarding house faces Broadway (south)

## Gaps

- Single corner photo (caption NW; read as looking NW at south gable + east side, matching text doors/lean-to/garage positions): west tripart sash and north gable from text only, east/north opening counts from photo + inference.
- ML footprint 8.8x9.45 m (79.8 m2) vs 816 sq ft (75.8 m2) first floor; main block + rear lean-to kept within footprint, second-floor 624 sq ft difference not expressed externally.
- Central corbelled brick chimney modeled per text but not visible in photo p.1 (behind ridge or removed): flagged mismatch.
- ML height 2.55 m rejected; eave 5.7 m / ridge 8.3 m / chimney 8.8 m inferred. White siding/dark roof from B/W photo; enclosed porch (32 sq ft) not located in photo, possibly the rear lean-to.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
