---
nrhp_ref: '13000118'
nrhp_refs_all:
- '13000118'
name: Waverley Country Club Clubhouse
state: oregon
county: Clackamas
county_slug: clackamas
city: Portland
address: 100 SE. Waverly Dr.
gers_id: b2249e61-4fbe-4aee-921f-170f9ec208e6
status: held
publishable: false
held_reason: Footprint 509m2 is only a fragment of 64,000sqft clubhouse (1913 2st + 1930 addition); modelled
  on footprint, needs rematch to full building
lon: -122.6604213
lat: 45.4507378
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000118
  review: pipeline/manual-review/13000118-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 509m2 is only a fragment of 64,000sqft clubhouse (1913 2st + 1930 addition);
    modelled on footprint, needs rematch to full building
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 509m2 is only a fragment of 64,000sqft clubhouse
    (1913 2st + 1930 addition); modelled on footprint, needs rematch to full building | Verdict: Held
    for rematch after independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/13000118.py
model_file: models/oregon/clackamas/models-by-gers/b2249e61-4fbe-4aee-921f-170f9ec208e6.gltf
index: models/oregon/clackamas/index.yaml
---

# 13000118 — Waverley Country Club Clubhouse

100 SE. Waverly Dr., Portland, Clackamas County, Oregon.

Status **held** — held: Footprint 509m2 is only a fragment of 64,000sqft clubhouse (1913 2st + 1930 addition); modelled on footprint, needs rematch to full building. GERS `b2249e61-4fbe-4aee-921f-170f9ec208e6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000118.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 509m2 is only a fragment of 64,000sqft clubhouse (1913 2st + 1930 addition); modelled on footprint, needs rematch to full building | Verdict: Held for rematch after independent review.
