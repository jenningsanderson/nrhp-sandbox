---
nrhp_ref: '10000132'
nrhp_refs_all:
- '10000132'
name: Northern Pacific Railway Depot
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 500 Pacific Ave
gers_id: 92530787-4804-40d3-bfa2-a495ebb65e4f
status: finished
publishable: true
held_reason: null
lon: -105.84870498000001
lat: 46.40313022
eave_height_m: 3.72
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000132
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Overture footprint 46.7x12.56m vs nomination approx 145x40ft (44.2x12.2m): slightly
    long, possibly roof overhang traced. Model rooted to footprint; central bay length 19.0m inferred
    (not stated), flanks 13.85m each, flanking depth 3ft narrower per text.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/10000132.py
model_file: models/montana/custer/models-by-gers/92530787-4804-40d3-bfa2-a495ebb65e4f.gltf
index: models/montana/custer/index.yaml
anchor:
  lon: -105.84870498000001
  lat: 46.40313022
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000006ce9d1544f765ac061b6aee29e3347401b79c5f855765ac06d9d6e8f9433474022fab5f553765ac0cd97721992334740a90a57514d765ac0c2b0b26c9c3347406ce9d1544f765ac061b6aee29e334740
  bbox:
  - -105.8489973
  - 46.4028961
  - -105.8484691
  - 46.4032863
  index_anchor_offset_m: 4.83
---

# 10000132 — Northern Pacific Railway Depot

500 Pacific Ave, Miles City, Custer County, Montana.

Status **finished**. GERS `92530787-4804-40d3-bfa2-a495ebb65e4f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000132.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-and-one-half story, central bay flanked by single, centered, one-story bays
- measures approximately 40 feet by 145 feet
- low-slung hipped roofline extends past the plane of the exterior walls
- soldiered belt courses of tan Hebron brick ring the building
- tall, brick corbelled chimney rises from the intersection of the east and central bay
- half-story features three evenly-spaced arched windows at both the north and south

## Footprint mismatch

Overture footprint 46.7x12.56m vs nomination approx 145x40ft (44.2x12.2m): slightly long, possibly roof overhang traced. Model rooted to footprint; central bay length 19.0m inferred (not stated), flanks 13.85m each, flanking depth 3ft narrower per text.

## Gaps

- Photos PDF is NPS not-digitized placeholder (1 page viewed); sculpted from Section 7 + continuation text only, no photo comparison possible.
- Heights not stated: flank eave 4.0m/ridge 6.1m, central eave 7.15m/ridge 8.6m, chimney 9.7m estimated from 1.5-story form; Overture ML 3.72m approx flank eave.
- Central bay length, window sizes/spacing and hip pitch inferred from fenestration description.
- NP monad medallions simplified to trim disc + dark centre; plywood boarding over windows not modeled (openings shown glazed); shed extension east north door simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
