---
nrhp_ref: '99000342'
nrhp_refs_all:
- '99000342'
name: Lewis, Samuel, House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 308 S. Bozeman Ave.
gers_id: 9afc27d0-1c35-4d6e-a9d8-52d86455531e
status: finished
publishable: true
held_reason: null
lon: -111.03407181818183
lat: 45.67591310909091
eave_height_m: 5.14
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000342
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Interpretive: stepped ML polygon read as main block + south cross-gable wing +
    east rear addition; exact wing/addition split at polygon steps is interpretation of S7+photos, porches
    project west of footprint. Front west justified by S Bozeman Ave east-side location + photo captions
    looking east/NE.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/99000342.py
model_file: models/montana/gallatin/models-by-gers/9afc27d0-1c35-4d6e-a9d8-52d86455531e.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03407181818183
  lat: 45.67591310909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000000b000000c472f0f12ec25bc0bd63c27982d64640bf73396f2dc25bc05223997a82d64640543310702dc25bc004f6e2d583d6464001c5234c2cc25bc099b5b9d683d646409684fa4c2cc25bc0f16a14ed85d64640240b98c02dc25bc05cab3dec85d64640ef6a03c12dc25bc02c0dfca886d646400b1c1a6030c25bc0038e4ea786d64640acfcd75e30c25bc063d009a183d646408fd25bf22ec25bc0f88fe0a183d64640c472f0f12ec25bc0bd63c27982d64640
  bbox:
  - -111.0342026
  - 45.6758568
  - -111.0339537
  - 45.6759845
  index_anchor_offset_m: 1.95
---

# 99000342 — Lewis, Samuel, House

308 S. Bozeman Ave., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `9afc27d0-1c35-4d6e-a9d8-52d86455531e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000342.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached two story Samuel Lewis House is in the Queen Anne Style with character-defining Eastlake ornamentation
- Unpainted red-orange brick composes most of the exterior
- north and south gable ends, as well as most dormers and pediments, are finished in wooden shingles in an imbricated pattern
- roof is a fairly steep gable across the central core, with lower cross gables projecting on either side
- Eastlake entrance porch with a steeply-pitched gabled roof supported by a series of robust turned wood posts and latticework
- rectangular stained glass transoms in a variety of colors and patterns

## Footprint mismatch

Interpretive: stepped ML polygon read as main block + south cross-gable wing + east rear addition; exact wing/addition split at polygon steps is interpretation of S7+photos, porches project west of footprint. Front west justified by S Bozeman Ave east-side location + photo captions looking east/NE.

## Gaps

- Overture height 5.14/7.72m rejected: 2-story steep-gable house, eave 6.0/ridge 9.7/chimney 10.6m by photo proportion
- Canted corners simplified to projecting central bay; Eastlake carving/spindlework suggested by frieze/lattice geometry only
- Stained-glass transoms are trim-toned panels (no photo textures, no color pattern)
- Non-contributing garage/studio (photo p.5) not modeled
- Trees/landscaping obscuring front in photos; some fenestration inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
