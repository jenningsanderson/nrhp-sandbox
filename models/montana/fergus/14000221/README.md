---
nrhp_ref: '14000221'
nrhp_refs_all:
- '14000221'
name: St. Wenceslaus Catholic Church
state: montana
county: Fergus
county_slug: fergus
city: Danvers
address: 7724 Danvers Rd.
gers_id: 51b4388a-3eee-4d19-80c1-fbefb4ee7719
status: finished
publishable: true
held_reason: null
lon: -109.71697438000001
lat: 47.22440588
eave_height_m: 3.54
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000221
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
  footprint_mismatch: 'ML footprint is a plain 7.62x16.56m rectangle: it overstates the c.1952 vestibule
    corners (vestibule modeled narrower, centred) and omits the east cellar-stair extension, which protrudes
    ~1.2m beyond the footprint east edge per photo/text.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/14000221.py
model_file: models/montana/fergus/models-by-gers/51b4388a-3eee-4d19-80c1-fbefb4ee7719.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.71697438000001
  lat: 47.22440588
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000aaf1d24de26d5bc005099b4bbb9c4740af0793e2e36d5bc0774eb340bb9c4740aff089d0e36d5bc01afcfd62b69c4740aadac93be26d5bc0a9b6e56db69c4740aaf1d24de26d5bc005099b4bbb9c4740
  bbox:
  - -109.717034
  - 47.224316
  - -109.7169332
  - 47.2244658
  index_anchor_offset_m: 1.8
---

# 14000221 — St. Wenceslaus Catholic Church

7724 Danvers Rd., Danvers, Fergus County, Montana.

Status **finished**. GERS `51b4388a-3eee-4d19-80c1-fbefb4ee7719`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000221.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-story, white, clapboard church
- steeple above the south gable-end
- centered, gable-roofed entry/vestibule addition flanked by single window openings
- five-light circular window provides light to the choir loft from high in the gable end
- Simple stickwork vergeboard ornaments the rake ends of the main gable
- square, wooden louvered belfry set on a flared base and capped by a tall pyramidal spire with flared eaves

## Footprint mismatch

ML footprint is a plain 7.62x16.56m rectangle: it overstates the c.1952 vestibule corners (vestibule modeled narrower, centred) and omits the east cellar-stair extension, which protrudes ~1.2m beyond the footprint east edge per photo/text.

## Gaps

- Photos PDF is NPS not-digitized placeholder; photos viewed are those embedded in nomination Text PDF pp.24,31-40
- Heights by photo proportion (eave 4.3m, ridge 7.5m, spire 12.4m, cross 13.3m); Overture ML height 3.54m rejected as too low for nave walls
- Contributing outhouse NE of church not modeled (separate building)
- Stickwork vergeboard suggested by rake trim, not full fretwork; gold-tinted glass not distinguished from dark accent
- Review renderer shades white clapboard grey; glTF wall color is near-white

## Judge / review summary

_No judge/review summary recorded in index.yaml._
