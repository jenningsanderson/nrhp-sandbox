---
nrhp_ref: '14000812'
nrhp_refs_all:
- '14000812'
name: Aloha Farmhouse
state: oregon
county: Washington
county_slug: washington
city: Beaverton
address: 1080 SW. 197th Ave.
gers_id: 885f0ded-0802-4386-8da3-cf6608158421
status: finished
publishable: true
held_reason: null
lon: -122.87909442666667
lat: 45.51199179333333
eave_height_m: 3.05
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000812
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/14000812.py
model_file: models/oregon/washington/models-by-gers/885f0ded-0802-4386-8da3-cf6608158421.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.87909442666667
  lat: 45.51199179333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000b40bbc4942b85ec0dd9156218ac146408b8c0e4842b85ec0b95917128bc1464013f7b3b343b85ec036d71f178bc14640a8b68ab443b85ec01edd088b8ac146405f5d15a845b85ec0c5d9be918ac14640127bb2ac45b85ec002fedfc787c1464012503cc244b85ec0afff84c487c14640726f7ec344b85ec0df6fb4e386c146409634907843b85ec0f7b182df86c1464037154e7743b85ec0670b08ad87c14640f0c7485142b85ec07f4dd6a887c146402668dd5042b85ec0e4e434fa87c1464050ab43c93fb85ec0a928a8f287c14640334d7dc53fb85ec0a2d5c9198ac14640b40bbc4942b85ec0dd9156218ac14640
  bbox:
  - -122.8792526
  - 45.5119285
  - -122.8788923
  - 45.5120572
  index_anchor_offset_m: 1.75
---

# 14000812 — Aloha Farmhouse

1080 SW. 197th Ave., Beaverton, Washington County, Oregon.

Status **finished**. GERS `885f0ded-0802-4386-8da3-cf6608158421`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000812.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photo palette/openings unverified (not digitized); loggia/outbuilding split within footprint inferred from text SE-corner description; chimney above Overture 5.4 ridge
- Render1->2 + independent-review render3 recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000812 Aloha Farmhouse — REVIEW**

Status: **publishable**

Evidence: Text read; Photos PDF is 'not yet digitized' placeholder (viewed) — SUBSTITUTE web summary labelled in metadata. 1-story beveled-siding Craftsman/Belluschi, wood-shake E-W side gable, broken N/S gables, open loggia to shiplap outbuilding, concrete chimney.

Iteration (render1 -> render2, vs photo/text): Render1 broken gables oversized, knee brackets floating dots -> shrank gables, tucked brackets. Render2 reads as low farmhouse + loggia/outbuilding vs text.

Gaps/held: Palette/openings unverified (photos not digitized); loggia/outbuilding split inferred. Not held — footprint matches queue evidence.

Script: `pipeline/manual/14000812.py` · Renders: render1, render2

### Independent review (render3)

Reviewer did not sculpt this model. Verdict: **publishable** (held preserved: false).

Re-read cache Text (loggia/outbuilding pp. description); Photos placeholder viewed again (not digitized, substitute labelled). Render2 largest defect: door floating over open loggia (panels on long north edge) + hollow outbuilding. Fixed: woodshed opening + 5-panel door on outbuilding north wall only, outbuilding capped. Render3 viewed: floating door gone, outbuilding solid; loggia roof still stops short of outbuilding east end and palette/openings remain unverified. Footprint: point-in + exact address + name 1.00, house+loggia+outbuilding complex matches text; not held.

Renders: render1, render2, render3
