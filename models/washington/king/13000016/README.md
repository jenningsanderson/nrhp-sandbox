---
nrhp_ref: '13000016'
nrhp_refs_all:
- '13000016'
name: Admiral's House, 13th Naval District
state: washington
county: King
county_slug: king
city: Seattle
address: 2001 W. Garfield St.
gers_id: 1d5580d7-6286-435c-b161-0cc337eed1f7
status: finished
publishable: true
held_reason: null
lon: -122.3886026
lat: 47.6319762
eave_height_m: 6.9
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000016
  review: pipeline/manual-review/13000016-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check;
    independent review is a separate later pass, not claimed here). judgeSelfCheck: features=4.0, footprint=4.5,
    massing=4.0, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review
    not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/13000016.py
model_file: models/washington/king/models-by-gers/1d5580d7-6286-435c-b161-0cc337eed1f7.gltf
index: models/washington/king/index.yaml
---

# 13000016 — Admiral's House, 13th Naval District

2001 W. Garfield St., Seattle, King County, Washington.

Status **finished**. GERS `1d5580d7-6286-435c-b161-0cc337eed1f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000016.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Awning/balustrade detail simplified; garage separate, not modeled
- Interior/landscape not modeled

## Judge / review summary

Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check; independent review is a separate later pass, not claimed here). judgeSelfCheck: features=4.0, footprint=4.5, massing=4.0, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
