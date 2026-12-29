---
nrhp_ref: '16000881'
nrhp_refs_all:
- '16000881'
name: Camp White Station Hospital Administration Building
state: oregon
county: Jackson
county_slug: jackson
city: White City
address: 8495 Crater Lake Hwy.
gers_id: 5473248f-7bbe-4346-a827-ee0629dd9bb2
status: held
publishable: false
held_reason: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways
  vs 52x140ft U; single volume misrepresents complex
lon: -122.8402832
lat: 42.4395414
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000881
  review: pipeline/manual-review/16000881-REVIEW.md
quality:
  verdict: held
  held_reason: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways
    vs 52x140ft U; single volume misrepresents complex
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways
    vs 52x140ft U; single volume misrepresents complex
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/16000881.py
model_file: models/oregon/jackson/models-by-gers/5473248f-7bbe-4346-a827-ee0629dd9bb2.gltf
index: models/oregon/jackson/index.yaml
---

# 16000881 — Camp White Station Hospital Administration Building

8495 Crater Lake Hwy., White City, Jackson County, Oregon.

Status **held** — held: HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways vs 52x140ft U; single volume misrepresents complex. GERS `5473248f-7bbe-4346-a827-ee0629dd9bb2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000881.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 86x86m merges admin building with connected station-hospital wings/hallways vs 52x140ft U; single volume misrepresents complex

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held
