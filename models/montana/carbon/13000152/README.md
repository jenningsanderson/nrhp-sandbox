---
nrhp_ref: '13000152'
nrhp_refs_all:
- '13000152'
name: Kose Hall
state: montana
county: Carbon
county_slug: carbon
city: Belfry
address: 216 Broadway Ave.
gers_id: 90d07447-c9ea-4490-8c8d-f08a84ff5722
status: finished
publishable: true
held_reason: null
lon: -109.0081133
lat: 45.1427475
eave_height_m: 5.56
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000152
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: OSM rectangle 14.5x18.7m used for width/depth, but depth may include full-width
    porch and/or rear noncontributing storage building; no text dimensions to verify. Overture height
    5.56m rejected as too low for two stories + parapet.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/13000152.py
model_file: models/montana/carbon/models-by-gers/90d07447-c9ea-4490-8c8d-f08a84ff5722.gltf
index: models/montana/carbon/index.yaml
---

# 13000152 — Kose Hall

216 Broadway Ave., Belfry, Carbon County, Montana.

Status **finished**. GERS `90d07447-c9ea-4490-8c8d-f08a84ff5722`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000152.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story sandstone Western Commercial style building with a one story addition on the west
- faces north onto Broadway Avenue
- flat roof sheathed in asphalt
- walls of the two-story section have stepped parapets with embedded, partially exposed, brick chimneys
- front facade has a projecting sandstone cornice and belt course
- four window openings on the ground floor facade; each is infilled with tongue-and-groove wood siding

## Footprint mismatch

OSM rectangle 14.5x18.7m used for width/depth, but depth may include full-width porch and/or rear noncontributing storage building; no text dimensions to verify. Overture height 5.56m rejected as too low for two stories + parapet.

## Gaps

- TEXT ONLY: Photos PDF is NPS not-yet-digitized placeholder (1 page, verified) - no photo review possible; proportions inferred from text/story counts
- Noncontributing 1998 storage building behind (south) not modeled
- Exact split/depths inferred: east/west halves per Sanborn summary in text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
