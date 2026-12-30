---
nrhp_ref: '100001895'
nrhp_refs_all:
- '100001895'
name: Draft Horse Barn, Fergus County Fairgrounds
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 1000 US 191
gers_id: c7999216-8a1b-4dec-b58c-fb2cfba16c57
status: finished
publishable: true
held_reason: null
lon: -109.43030920000001
lat: 47.083739200000004
eave_height_m: 3.85
total_height_m: 6.14
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001895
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
  footprint_mismatch: 'OSM footprint 18.4x30.7m vs text 56x100ft (17.1x30.5m): depth matches, width 1.3m
    wider than nominated; footprint kept (Overture-rooted), facade bays stretched accordingly.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100001895.py
model_file: models/montana/fergus/models-by-gers/c7999216-8a1b-4dec-b58c-fb2cfba16c57.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.43030920000001
  lat: 47.083739200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000850a0e2f885b5bc098512cb7b48a474049be1248895b5bc099d6a6b1bd8a4740234c512e8d5b5bc070438cd7bc8a474047567e198c5b5bc06ebe11ddb38a4740850a0e2f885b5bc098512cb7b48a4740
  bbox:
  - -109.430492
  - 47.083614
  - -109.430187
  - 47.083914
  index_anchor_offset_m: 3.59
---

# 100001895 — Draft Horse Barn, Fergus County Fairgrounds

1000 US 191, Lewistown, Fergus County, Montana.

Status **finished**. GERS `c7999216-8a1b-4dec-b58c-fb2cfba16c57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001895.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 100' x 56' Draft Horse Barn is a gable-roofed, one-story structure
- roof rises from 7' along the side elevations to a height of 15' 6” at its ridge
- gable roof is hidden behind a graceful semicircular parapet that frames a fanlight window
- parapet is approximately 20' wide and rises about 8' above the main wall face
- Heavy corner pilasters flank the façade
- sliding wood doors with a decorative “double British brace” pattern

## Footprint mismatch

OSM footprint 18.4x30.7m vs text 56x100ft (17.1x30.5m): depth matches, width 1.3m wider than nominated; footprint kept (Overture-rooted), facade bays stretched accordingly.

## Gaps

- TEXT-ONLY: Photos PDF placeholder; no photos viewed
- Text heights internally tense: 7ft side plate + 7ft doors + parapet 8ft above wall face; modelled eave 2.55m incl. foundation, parapet 4.95m, ridge 4.72m (15.5ft text)
- Overture ML height 3.85m / manifest total 7.05m rejected against explicit text dimensions
- Side window pair positions reconstructed from counts/spacings in text; exact pair centres approximate
- Ventilator size estimated; total 6.14m is ventilator finial, parapet 4.95m, ridge 4.72m

## Judge / review summary

_No judge/review summary recorded in index.yaml._
