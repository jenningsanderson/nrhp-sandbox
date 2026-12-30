---
nrhp_ref: '83001059'
nrhp_refs_all:
- '83001059'
name: Davidson Building
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 301-303 E. Park St.
gers_id: a33e227c-b85f-4646-a10f-66f8b37fb603
status: finished
publishable: true
held_reason: null
lon: -112.9500319
lat: 46.12844802
eave_height_m: 5.4
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001059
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
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001059.py
model_file: models/montana/deer_lodge/models-by-gers/a33e227c-b85f-4646-a10f-66f8b37fb603.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.9500319
  lat: 46.12844802
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000025517985cf3c5cc0fe124c906c1047400fbff627cc3c5cc06ae3e36e6b1047405def4806ca3c5cc0044fc69d771047407381cb63cd3c5cc0997e2ebf7810474025517985cf3c5cc0fe124c906c104740
  bbox:
  - -112.9501661
  - 46.1282786
  - -112.9498306
  - 46.1286849
  index_anchor_offset_m: 4.53
---

# 83001059 — Davidson Building

301-303 E. Park St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `a33e227c-b85f-4646-a10f-66f8b37fb603`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001059.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story structure on a regular rectangular plan
- bartizan of granite and brick at the second level and a slender cast iron column and corner cut out and building entry at the first level
- Slender cast iron members make an open grid for store front glazing with recessed rail and stile entry doors and a horizontal band of small obscure glass blocks of a lavendar hue
- second level of the north facade is tripartite in design with a centralized Serliano motif flanked by two projecting bay windows on brackets
- bay windows are surmounted by blind arcades, surmounted by a string course and topped with corbelled brick blocking course
- central bay has a terra-cotta plaque featuring the characters 'The Davidson' and '1896', surmounted by a truncated broken pediment

## Gaps

- PROVISIONAL MATCH: exact address in footprint but NRHP point 387.7m away, low confidence; footprint 16.3x42.3m rotated rectangle followed, coordinator verify.
- Heights inferred from photo proportions (ML height 5.4m); east/south elevations unseen -- plain brick, sparse windows labeled inference.
- Plaque lettering, lavender glass-block tint (accent band), cast-iron detail simplified; brick color inferred (B/W photo).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
