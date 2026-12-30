---
nrhp_ref: '100005604'
nrhp_refs_all:
- '100005604'
name: Billy Miles & Bros. Grain Elevator
state: montana
county: Park
county_slug: park
city: Livingston
address: Jct. of East Park St. (US 89 Bus.) and North G St.
gers_id: 606d596f-b6b1-4ef3-a7c8-5db44b77fbc2
status: finished
publishable: true
held_reason: null
lon: -110.55419971428572
lat: 45.66632031428571
eave_height_m: 11.19
total_height_m: 22.86
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005604
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Major-ish: Overture polygon is a 27x24m hexagon including drive shed, white annex
    and yard; main crib modeled 12x11m at NE portion with annexes inside polygon. Height override: 22.86m
    (75ft) vs Overture ML 14.39m.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100005604.py
model_file: models/montana/park/models-by-gers/606d596f-b6b1-4ef3-a7c8-5db44b77fbc2.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.55419971428572
  lat: 45.66632031428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000093c4927277a35bc0976eb7c94dd546402630421d7ba35bc03f9182024ad546405d91f35979a35bc0e83d84a746d54640cff34cd477a35bc0e7374c3448d546400a3dac8177a35bc01704a09b47d546403b0f385c75a35bc06fe70cd649d5464093c4927277a35bc0976eb7c94dd54640
  bbox:
  - -110.5543893
  - 45.6662187
  - -110.5540381
  - 45.6664364
  index_anchor_offset_m: 6.49
---

# 100005604 — Billy Miles & Bros. Grain Elevator

Jct. of East Park St. (US 89 Bus.) and North G St., Livingston, Park County, Montana.

Status **finished**. GERS `606d596f-b6b1-4ef3-a7c8-5db44b77fbc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005604.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- constructed this 75,000-bushel grain elevator
- Metal sheeting protected the structure
- ghost sign still announces their products: Grain, Seed, Feed, and Hay
- 75-foot-tall prairie skyscraper
- iron-clad wooden elevator

## Footprint mismatch

Major-ish: Overture polygon is a 27x24m hexagon including drive shed, white annex and yard; main crib modeled 12x11m at NE portion with annexes inside polygon. Height override: 22.86m (75ft) vs Overture ML 14.39m.

## Gaps

- NPS Text/Photos PDFs are the not-digitized placeholder (1965-byte PNG); sculpted from SHPO/Historic Montana nomination-derived text + photos viewed, not the nomination itself
- Main crib 12x11m and annex placement estimated from photos within the annex-inclusive footprint polygon
- Sign lettering is simplified stroke geometry, not painted-letter fidelity; 'SEED' row omitted
- NE/rear fenestration and chop-house (originally NE end) inferred/absent

## Judge / review summary

_No judge/review summary recorded in index.yaml._
