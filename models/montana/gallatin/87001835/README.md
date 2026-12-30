---
nrhp_ref: '87001835'
nrhp_refs_all:
- '87001835'
name: Newman House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 216 N. Church
gers_id: b3cbe4eb-610c-4f9a-8b28-cef2e44305ba
status: finished
publishable: true
held_reason: null
lon: -111.03000296666667
lat: 45.6821331
eave_height_m: 7.0
total_height_m: 8.87
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001835.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001835.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001835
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
  footprint_mismatch: 'Minor: footprint north bar + south wing used as L-plan massing; porch fills west
    ell recess and projects ~0.2 m west of footprint polygon. Detached garage at right rear in photo is
    outside footprint and excluded.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001835.py
model_file: models/montana/gallatin/models-by-gers/b3cbe4eb-610c-4f9a-8b28-cef2e44305ba.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03000296666667
  lat: 45.6821331
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000009000000b222b42feac15bc00c93a98251d7464069ddabfbecc15bc09b4d918d51d74640bcdb06ffecc15bc07edef9ea4fd746403f02dab1ecc15bc0e91e23ea4fd74640fe405eb4ecc15bc013002da74ed7464094ef6316ebc15bc001c34da14ed74640a0104b14ebc15bc01370bec74fd7464005210f33eac15bc0bf7163c44fd74640b222b42feac15bc00c93a98251d74640
  bbox:
  - -111.0300901
  - 45.6820871
  - -111.0299186
  - 45.6821763
  index_anchor_offset_m: 1.95
---

# 87001835 — Newman House

216 N. Church, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `b3cbe4eb-610c-4f9a-8b28-cef2e44305ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001835.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached two story single-family residence has an L-shaped plan with a hipped roof open porch in the interior of the ell
- porch features a spindle railing and fretwork and turned wooden post supports
- There are two entrances on the front (west) facade, each are paneled wooden doors with single lights
- windows in the structure are double-hung one-over-one double hung sash
- frame construction is finished in clapboard and the gable roof (with shed roof to the rear) is covered with wood shingles
- Corner boards are finished with decorative capitals at the eave line

## Footprint mismatch

Minor: footprint north bar + south wing used as L-plan massing; porch fills west ell recess and projects ~0.2 m west of footprint polygon. Detached garage at right rear in photo is outside footprint and excluded.

## Gaps

- Only one nomination photo (west facade, cars obscure base); north/south/east fenestration inferred regular
- Rear east portion modeled as lower shed-roof volume per 'shed roof to the rear'; exact rear massing unseen
- No chimney in text or visible in photo; none modeled
- Vergeboard scrollwork approximated by dark shinglework gable panels; individual scroll/spindle vergeboard not modeled
- Siding color from B/W photo (light); exact paint color unknown

## Judge / review summary

_No judge/review summary recorded in index.yaml._
