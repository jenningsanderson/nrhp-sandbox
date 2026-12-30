---
nrhp_ref: '00001514'
nrhp_refs_all:
- '00001514'
name: New Brunswick House, The
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 325 East Front
gers_id: f6415dd6-1f89-416c-9edb-29fc7194a144
status: finished
publishable: true
held_reason: null
lon: -112.94825684
lat: 46.130436939999996
eave_height_m: 5.0
total_height_m: 7.72
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001514
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: true
  footprint_mismatch: 'Minor: 19.1x6.9 m rotated rectangle used as-is; long axis N-S consistent with north
    short facade and long east/west elevations in text+photos. Main block vs c.1910 south addition split
    inside footprint is interpretation, not a footprint edge.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001514.py
model_file: models/montana/deer_lodge/models-by-gers/f6415dd6-1f89-416c-9edb-29fc7194a144.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.94825684
  lat: 46.130436939999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000011381268b03c5cc0f126648cb4104740f937c368b13c5cc0dce2d011af1047403b2d89fdaf3c5cc07d224f92ae104740532dd8fcae3c5cc09266e20cb410474011381268b03c5cc0f126648cb4104740
  bbox:
  - -112.9483282
  - 46.1303275
  - -112.9481804
  - 46.1305099
  index_anchor_offset_m: 2.03
---

# 00001514 — New Brunswick House, The

325 East Front, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `f6415dd6-1f89-416c-9edb-29fc7194a144`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001514.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, wood-frame multiple dwelling features a flat roof, wood weatherboard siding, and a stone foundation
- home features a rectangular plan, and the original door and window units predominate. An asymmetrical fenestration appears
- flat parapet wall with a wide band of trim lines the roof, and cornerboards appear
- interior brick chimney pierces the flat roof
- north facade features two original 4/4 double hung window units in the upper and lower levels
- east end of the lower level features the main entrance to the building

## Footprint mismatch

Minor: 19.1x6.9 m rotated rectangle used as-is; long axis N-S consistent with north short facade and long east/west elevations in text+photos. Main block vs c.1910 south addition split inside footprint is interpretation, not a footprint edge.

## Gaps

- Parapet height 6.6 m is manifest area-default (Overture height missing), not measured
- Main/addition split at s=-2 m inside footprint is interpretation; addition parapet set 0.13 m lower
- West upper openings: text says all six boarded, Photo p.1 shows several dark/open; model alternates boarded and glazed and labels the disagreement
- External south stair simplified to stepped boxes; exact stringer/rail geometry inferred from Photo p.3
- Brick laundry house (323 E. Front, Photo p.5) and sheds excluded as separate buildings

## Judge / review summary

_No judge/review summary recorded in index.yaml._
