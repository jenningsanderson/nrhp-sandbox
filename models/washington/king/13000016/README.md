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
lon: -122.38860701578949
lat: 47.631971078947366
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
anchor:
  lon: -122.38860701578949
  lat: 47.631971078947366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 010300000001000000130000003afaa93be0985ec093848e67e1d04740e1c84d1ee0985ec069d7ce41e1d0474023be13b3de985ec0c791184ee3d047407c7c4276de985ec04ab8eb00e3d047402922c32ade985ec020c3746be3d047401da5b7e4dd985ec0a3cfa2d2e3d04740a688c21dde985ec0a32bc71ae4d04740ee9980badc985ec049ac7b1ae6d04740cb64dde4dc985ec07e912b50e6d04740b96fb54edc985ec013656f29e7d0474095230967dc985ec096157948e7d04740538a671ade985ec0d083166de9d04740ac8a15dade985ec0f48d4358e8d0474047f3b688de985ec00641ecf1e7d047407b9ee4b3e1985ec0fd48b65fe3d047408dadb195e1985ec03edc1f39e3d04740802d0a16e2985ec0c278bc7fe2d047409fbf1ab1e0985ec022591bbee0d047403afaa93be0985ec093848e67e1d04740
  bbox:
  - -122.3887992
  - 47.6318586
  - -122.3884465
  - 47.6321236
  index_anchor_offset_m: 0.66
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
