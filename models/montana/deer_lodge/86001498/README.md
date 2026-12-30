---
nrhp_ref: '86001498'
nrhp_refs_all:
- '86001498'
name: Club Moderne
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 811 E. Park
gers_id: da87f1dc-ae32-4cb7-aff9-a135a874b44a
status: finished
publishable: true
held_reason: null
lon: -112.94279362
lat: 46.12736794
eave_height_m: 5.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001498
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86001498.py
model_file: models/montana/deer_lodge/models-by-gers/da87f1dc-ae32-4cb7-aff9-a135a874b44a.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.94279362
  lat: 46.12736794
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000689da7f0563c5cc042dab57350104740a9ceb40e583c5cc06fe70cd6491047402d40db6a563c5cc040ab274e4910474022af624c553c5cc07edef9ea4f104740689da7f0563c5cc042dab57350104740
  bbox:
  - -112.9428746
  - 46.1272371
  - -112.9427062
  - 46.1274552
  index_anchor_offset_m: 2.43
---

# 86001498 — Club Moderne

811 E. Park, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `da87f1dc-ae32-4cb7-aff9-a135a874b44a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001498.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one story, rectangular-shaped, Art Moderne style building measuring 80' long and 24' wide
- main entrance, recessed in the curved northwest corner
- carrara glass covering all of the short facade along Park St. and a portion of the building facing Ash St.
- lower half of the corner front is divided by horizontal bands of black, ivory and gray carrara glass
- Two large, aluminum frame fixed windows pierce the north facade
- curving canopy of black and tan carrara glass covers the entrance

## Gaps

- Signs modeled as blank black panels/blades without lettering or neon.
- Interior photos (pp.3,5,7) not modeled; east/rear elevations inferred plain siding with small windows.
- Heights inferred from photo (no Overture height); carrara band colors approximated with 4-material palette.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
